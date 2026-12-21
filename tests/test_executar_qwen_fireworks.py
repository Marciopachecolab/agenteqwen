import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest.mock import MagicMock, patch

import executar_qwen_fireworks as launcher


class FireworksLauncherTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.project = self.base / "project"
        self.output = self.base / "fireworks" / "execucoes"
        dataset = self.project / "data/dataset/phonetics/dev.json"
        template = self.project / "configs/qwen8b_agent-period-apply-rebuilt.json"
        dataset.parent.mkdir(parents=True)
        template.parent.mkdir(parents=True)
        self.entries = [{"id": str(i), "etymon": f"word{i}"} for i in range(8)]
        self.template = {"provider": "kaggle", "output": "react/loop6", "agent": True,
                         "prompt": "react-period-apply", "context": "rebuilt", "max_turns": 40,
                         "tools": ["latin_form", "start_derivation", "rules_in_period", "apply_rule", "submit"]}
        dataset.write_text(json.dumps(self.entries), encoding="utf-8")
        template.write_text(json.dumps(self.template), encoding="utf-8")
        self.addCleanup(patch.stopall)
        patch.object(launcher, "LOOP", self.project).start()
        patch.object(launcher, "OUT", self.output).start()

    def test_both_models_have_isolated_data_and_explicit_metadata(self):
        for model, thinking in [("qwen3:8b", "desligado"), ("qwen3:14b", "ligado")]:
            with self.subTest(model=model):
                folder = launcher.new_run(model, 2, thinking)
                self.assertEqual(folder.parent, self.output)
                config = json.loads((folder / "config.json").read_text(encoding="utf-8"))
                metadata = json.loads((folder / "execucao.json").read_text(encoding="utf-8"))
                words = json.loads((folder / "data/dataset/phonetics/dev.json").read_text(encoding="utf-8"))
                self.assertEqual(config["model"], launcher.MODELS[model])
                self.assertEqual(config["provider"], "fireworks")
                self.assertEqual(config["tools"], self.template["tools"])
                self.assertEqual(config["max_turns"], 40)
                self.assertEqual(config["context"], "rebuilt")
                self.assertEqual(config["extra"]["chat_template_kwargs"]["enable_thinking"], thinking == "ligado")
                self.assertIsNone(metadata["context_tokens"])
                self.assertEqual(metadata["deployment"], launcher.MODELS[model])
                self.assertEqual(words, self.entries[:2])
        original = json.loads((self.project / "data/dataset/phonetics/dev.json").read_text(encoding="utf-8"))
        self.assertEqual(original, self.entries)
        self.assertEqual(json.loads((self.project / "configs/qwen8b_agent-period-apply-rebuilt.json").read_text()), self.template)

    def test_missing_key_does_not_create_results_or_start_subprocess(self):
        with patch.object(launcher, "validate_environment", return_value="pixi"), \
             patch.dict(os.environ, {}, clear=True), patch.object(launcher.subprocess, "run") as run:
            with self.assertRaisesRegex(RuntimeError, "FIREWORKS_API_KEY"):
                launcher.main(["--modelo", "qwen3:8b", "--palavras", "1"])
            run.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_launch_passes_key_only_in_environment_and_uses_remote_runner(self):
        with patch.object(launcher, "validate_environment", return_value="pixi"), \
             patch.dict(os.environ, {"FIREWORKS_API_KEY": "fake-test-key"}, clear=True), \
             patch.object(launcher.subprocess, "run") as run:
            launcher.main(["--modelo", "qwen3:14b", "--palavras", "1", "--thinking", "ligado"])
        command = run.call_args.args[0]
        self.assertIn(str(launcher.RUNNER), command)
        self.assertEqual(run.call_args.kwargs["env"]["FIREWORKS_API_KEY"], "fake-test-key")
        self.assertNotIn("fake-test-key", " ".join(command))
        for path in self.output.rglob("*.json"):
            self.assertNotIn("fake-test-key", path.read_text(encoding="utf-8"))

    def test_prepare_only_installs_pinned_environment_without_key(self):
        with patch.object(launcher, "validate_environment", return_value="pixi"), \
             patch.dict(os.environ, {}, clear=True), patch.object(launcher.subprocess, "run") as run:
            launcher.main(["--preparar"])
        self.assertEqual(run.call_args.args[0][:3], ["pixi", "install", "--locked"])
        self.assertFalse(self.output.exists())

    def test_invalid_count_does_not_create_results(self):
        with self.assertRaises(RuntimeError):
            launcher.new_run("qwen3:8b", 9, "desligado")
        self.assertFalse(self.output.exists())

    def test_remote_runner_registers_provider_and_redirects_evaluation(self):
        folder = launcher.new_run("qwen3:8b", 1, "desligado")
        spec = importlib.util.spec_from_file_location("fireworks_loop_runner", launcher.RUNNER)
        adapter = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(adapter)
        fake_src = types.ModuleType("src")
        fake_src.run = types.SimpleNamespace(PROVIDERS={}, main=MagicMock())
        fake_src.rule_choice = types.SimpleNamespace(main=MagicMock())

        def report():
            self.assertEqual(fake_src.run.RUNS, folder / "runs")
            self.assertEqual(sys.argv[1], json.loads((folder / "config.json").read_text())["name"])

        fake_src.rule_choice.main.side_effect = report
        with patch.dict(sys.modules, {"src": fake_src}), \
             patch.object(sys, "argv", [str(launcher.RUNNER), str(self.project), str(folder)]), \
             patch.object(sys, "path", sys.path.copy()):
            adapter.main()
        provider = fake_src.run.PROVIDERS["fireworks"]
        self.assertEqual(provider["api_key_env"], "FIREWORKS_API_KEY")
        self.assertEqual(provider["base_url"], launcher.BASE_URL)
        self.assertTrue(provider["stream"])
        self.assertEqual(fake_src.run.ROOT, folder)
        fake_src.run.main.assert_called_once()
        fake_src.rule_choice.main.assert_called_once()


if __name__ == "__main__":
    unittest.main()
