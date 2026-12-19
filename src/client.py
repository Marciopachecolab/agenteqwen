"""Minimal OpenAI-compatible chat client (stdlib only).

Streaming keeps the connection active while a model thinks, so a slow server
doesn't drop long requests. Some providers (Groq) don't allow streaming with
json_schema, hence `stream=False`.
"""

import json
import urllib.error
import urllib.request
from typing import Optional


class HTTPError(RuntimeError):
    def __init__(self, code: int, body: str):
        super().__init__(f"HTTP {code}: {body[:500]}")
        self.code = code


def call(model: str, base_url: str, messages: list, schema: Optional[dict],
         api_key: Optional[str] = None, stream: bool = True,
         extra: Optional[dict] = None, timeout: int = 300,
         tools: Optional[list] = None, tool_choice=None) -> dict:
    """Returns {content, reasoning, tool_calls, finish_reason, usage}. Raises on HTTP/network errors.

    `schema` (json_schema answer format) can be None, e.g. for the agent, whose answer
    comes through a tool. `tools` are OpenAI-style function specs; `tool_calls` is then
    a list of {id, name, arguments (JSON string)}, empty when the model called none.
    `extra` is merged into the request body (provider-specific params).
    With streaming, `timeout` is the max silence between two chunks.
    """
    body = {"model": model, "messages": messages}
    if schema is not None:
        body["response_format"] = {
            "type": "json_schema",
            "json_schema": {"name": "derivation", "strict": True, "schema": schema},
        }
    if tools:
        body["tools"] = tools
        if tool_choice:
            body["tool_choice"] = tool_choice
    if stream:
        body.update(stream=True, stream_options={"include_usage": True})
    body.update(extra or {})
    # Cloudflare (Groq) blocks the default Python-urllib User-Agent (error 1010)
    headers = {"Content-Type": "application/json", "User-Agent": "baseline-client/0.1"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urllib.request.Request(f"{base_url.rstrip('/')}/chat/completions",
                                 data=json.dumps(body).encode(), headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return _read_stream(r) if stream else _read_full(json.load(r))
    except urllib.error.HTTPError as e:
        raise HTTPError(e.code, e.read().decode(errors="replace")) from e


def _reasoning(d: dict) -> str:
    return d.get("reasoning_content") or d.get("reasoning") or ""


def _read_full(data: dict) -> dict:
    choice = data["choices"][0]
    msg = choice["message"]
    calls = [{"id": c["id"], "name": c["function"]["name"], "arguments": c["function"].get("arguments") or "{}"}
             for c in msg.get("tool_calls") or []]
    return {"content": msg.get("content") or "", "reasoning": _reasoning(msg) or None,
            "tool_calls": calls, "finish_reason": choice.get("finish_reason"), "usage": data.get("usage")}


def _read_stream(r) -> dict:
    content, reasoning, finish_reason, usage = [], [], None, None
    calls = {}  # index -> {id, name, arguments}: tool calls arrive in pieces
    for raw in r:
        line = raw.decode("utf-8").strip()
        if not line.startswith("data:"):
            continue
        data = line[5:].strip()
        if data == "[DONE]":
            break
        chunk = json.loads(data)
        usage = chunk.get("usage") or usage
        for choice in chunk.get("choices") or []:
            delta = choice.get("delta") or {}
            content.append(delta.get("content") or "")
            reasoning.append(_reasoning(delta))
            for tc in delta.get("tool_calls") or []:
                c = calls.setdefault(tc.get("index", 0), {"id": "", "name": "", "arguments": ""})
                c["id"] = tc.get("id") or c["id"]
                fn = tc.get("function") or {}
                c["name"] += fn.get("name") or ""
                c["arguments"] += fn.get("arguments") or ""
            finish_reason = choice.get("finish_reason") or finish_reason
    return {"content": "".join(content), "reasoning": "".join(reasoning) or None,
            "tool_calls": [calls[i] for i in sorted(calls)], "finish_reason": finish_reason, "usage": usage}


# --- Ollama native generate (raw) mode -------------------------------------------
# For thinking models like qwen3-vl:8b, the OpenAI-compatible /v1/chat/completions
# endpoint and the native /api/chat get stuck in the "thinking" renderer and never
# emit content. /api/generate with raw=True bypasses the renderer, and `format`
# (a JSON schema) forces structured output. This combination was verified to return
# valid JSON quickly (see TUTORIAL_boost.md).

# Keys accepted by Ollama's `options` object in /api/generate.
OLLAMA_OPTION_KEYS = {
    "num_predict", "num_ctx", "num_keep", "seed", "temperature", "top_k", "top_p",
    "min_p", "typical_p", "repeat_last_n", "repeat_penalty", "presence_penalty",
    "frequency_penalty", "stop", "tfs_z", "mirostat", "mirostat_tau", "mirostat_eta",
    "penalize_newline", "numa", "num_batch", "num_gpu", "main_gpu", "low_vram",
    "f16_kv", "use_mmap", "use_mlock", "vocab_only", "logits_all", "n_predict",
}

DEFAULT_GENERATE_OPTIONS = {"num_predict": 700, "num_ctx": 2048, "temperature": 0}


def ollama_generate_url(base_url: str) -> str:
    """Turn an OpenAI-compatible base_url (…/v1) into Ollama's native /api/generate."""
    base = base_url.rstrip("/")
    if base.endswith("/v1"):
        base = base[:-3]
    return base + "/api/generate"


def call_generate_raw(model: str, base_url: str, prompt: str, schema: dict = None,
                      api_key: str = None, timeout: int = 300, options: dict = None,
                      extra: dict = None) -> dict:
    """Native Ollama /api/generate with raw=True and optional json_schema `format`.

    Returns the same shape as `call()` so agents can use it interchangeably:
    {content, reasoning, tool_calls, finish_reason, usage}. `extra` keys that are
    Ollama options go into `options`; other keys go to the top level of the body.
    """
    body = {"model": model, "prompt": prompt, "stream": False, "raw": True}
    opts = dict(DEFAULT_GENERATE_OPTIONS)
    for src in (options or {}, extra or {}):
        for key, value in src.items():
            if key in OLLAMA_OPTION_KEYS:
                opts[key] = value
            elif key in ("model", "prompt", "stream", "raw", "format"):
                continue
            else:
                body[key] = value
    body["options"] = opts
    if schema is not None:
        body["format"] = schema

    headers = {"Content-Type": "application/json", "User-Agent": "baseline-client/0.1"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    url = ollama_generate_url(base_url)
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            d = json.load(r)
    except urllib.error.HTTPError as e:
        raise HTTPError(e.code, e.read().decode(errors="replace")) from e
    usage = {
        "prompt_tokens": d.get("prompt_eval_count") or 0,
        "completion_tokens": d.get("eval_count") or 0,
    }
    return {
        "content": d.get("response") or "",
        "reasoning": d.get("thinking") or None,
        "tool_calls": [],
        "finish_reason": d.get("done_reason"),
        "usage": usage,
    }
