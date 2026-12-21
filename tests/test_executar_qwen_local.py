import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

import executar_qwen14b_local as launcher


class LauncherTests(unittest.TestCase):
    def test_menus_validate_and_return_values(self):
        with patch("builtins.input", side_effect=["x", "2", "1", "3"]):
            self.assertEqual(launcher.choose_options(), ("qwen3:14b", 4096, 3))

    def test_unload_all_checks_every_loaded_model(self):
        with patch.object(launcher, "request", side_effect=[
            {"models": [{"name": "a"}, {"name": "b"}]}, {}, {}, {"models": []}
        ]) as req:
            launcher.unload_all("http://localhost")
        self.assertEqual([call.args[2]["model"] for call in req.call_args_list[1:3]], ["a", "b"])
        self.assertTrue(all(call.args[2]["keep_alive"] == 0 for call in req.call_args_list[1:3]))

    def test_new_run_writes_only_selected_words_and_model(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            dataset = base / "qwen14/loop6/data/dataset/phonetics"
            config = base / "qwen14/loop6/configs"
            dataset.mkdir(parents=True)
            config.mkdir(parents=True)
            (dataset / "dev.json").write_text(json.dumps([
                {"id": str(i), "etymon": str(i)} for i in range(8)
            ]), encoding="utf-8")
            (config / "qwen8b_agent-period-apply-rebuilt.json").write_text(
                json.dumps({"output": "react/loop6", "provider": "kaggle"}), encoding="utf-8")
            with patch.object(launcher, "ROOT", base), patch.object(launcher, "OUT", base / "qwen14"), \
                 patch.object(launcher, "LOOP", base / "qwen14/loop6"):
                folder = launcher.new_run("qwen3:14b", 4096, 3)
            words = json.loads((folder / "data/dataset/phonetics/dev.json").read_text(encoding="utf-8"))
            settings = json.loads((folder / "config.json").read_text(encoding="utf-8"))
            self.assertEqual([word["id"] for word in words], ["0", "1", "2"])
            self.assertEqual(settings["model"], "qwen3:14b")
            self.assertEqual(len(json.loads((dataset / "dev.json").read_text(encoding="utf-8"))), 8)

    def test_main_verifies_context_before_starting_agent(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            process = MagicMock()
            def request(url, path, data=None, timeout=10):
                if path == "/api/tags":
                    return {"models": [{"name": "qwen3:8b"}]}
                if path == "/api/ps":
                    return {"models": [{"name": "qwen3:8b", "context_length": 8192}]}
                return {}
            with patch("sys.argv", ["executar_qwen14b_local.py"]), \
                 patch.object(launcher, "validate_environment", return_value="ollama"), \
                 patch.object(launcher, "unload_all"), patch.object(launcher, "request", side_effect=request), \
                 patch.object(launcher, "choose_options", return_value=("qwen3:8b", 4096, 1)), \
                 patch.object(launcher, "new_run", return_value=folder), \
                 patch.object(launcher, "start_server", return_value=(process, "http://isolated")), \
                 patch.object(launcher.subprocess, "run") as run:
                with self.assertRaisesRegex(RuntimeError, "Contexto solicitado"):
                    launcher.main()
                run.assert_not_called()
                process.terminate.assert_called_once()


if __name__ == "__main__":
    unittest.main()
