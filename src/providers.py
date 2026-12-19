"""Settings for each API provider; pick one with `run.py --provider <name>`."""

PROVIDERS = {
    "groq": {
        "name": "qwen",  # output folder: runs/baselines/<name>/
        "api_key_env": "GROQ_API_KEY",
        "base_url": "https://api.groq.com/openai/v1",
        "model": "qwen/qwen3.8-27b",
        "stream": False,  # Groq doesn't allow streaming with json_schema
        "sleep": 60,      # free plan: 1,000 output tokens/min, one answer is ~2,300
        "extra": {
            "reasoning_effort": "medium",   # without it Qwen doesn't think on Groq
            "reasoning_format": "parsed",   # thinking in its own field, not in the JSON
            # reserved up front against the per-minute output quota; keep it modest
            "max_completion_tokens": 4000,
        },
    },
    "openai": {
        "name": "gpt5",
        "api_key_env": "OPENAI_API_KEY",
        "base_url": "https://api.openai.com/v1",
        "model": "gpt-5",  # check the exact id available on the account
        "stream": True,
        "sleep": 1,
        "extra": {},
    },
    "azure": {  # GPT-5 deployed on the user's Azure AI Foundry resource
        "name": "gpt5",
        "api_key_env": "AZURE_OPENAI_API_KEY",
        "base_url": "https://manuelapacheco-de-andrade-5515-r.services.ai.azure.com/openai/v1",
        "model": "gpt-5",  # Azure deployment name
        "stream": True,
        "sleep": 1,
        "extra": {},
    },
    "kaggle": {  # Qwen3-8B served from the user's Kaggle notebook (OpenAI-compatible, e.g. vLLM)
        "name": "qwen3-8b-kaggle",
        # the Cloudflare tunnel URL changes at each notebook restart: set it in .env
        "base_url_env": "KAGGLE_BASE_URL",   # e.g. https://xxx.trycloudflare.com/v1
        "api_key_env": "KAGGLE_API_KEY",     # optional: only if the server was started with a key
        "api_key_optional": True,
        "model": "qwen3:8b",            # the name the server gives in /v1/models
        "stream": True,
        "sleep": 0,       # our own server: no rate limit
        "extra": {},
    },
    "ollama": {  # Qwen3-VL:8B served LOCALLY by Ollama (OpenAI-compatible endpoint, no key needed)
        "name": "qwen3-vl-8b",
        "base_url": "http://localhost:11434/v1",   # Ollama's OpenAI-compatible URL
        "api_key_env": "OLLAMA_API_KEY",   # Ollama does not require a key; kept for compatibility
        "api_key_optional": True,
        "model": "qwen3-vl:8b",            # the tag exactly as `ollama list` shows it
        "stream": True,
        "sleep": 0,       # local server: no rate limit
        "extra": {},
    },
}
