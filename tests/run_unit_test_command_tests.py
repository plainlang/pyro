#!/usr/bin/env python3
"""Verify unit-test command execution without a shell."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


RUNNER = Path(__file__).resolve().parents[1] / "skills/render-spec/scripts/run_unit_tests.py"


class UnitTestCommandTests(unittest.TestCase):
    def setUp(self):
        stage = tempfile.TemporaryDirectory()
        self.addCleanup(stage.cleanup)
        self.build = Path(stage.name) / "source with spaces"
        self.build.mkdir()
        (self.build / "fixture.txt").write_text("source", encoding="utf-8")

    def run_command(self, *command, timeout=10):
        return subprocess.run(
            [sys.executable, str(RUNNER), "--timeout", str(timeout), str(self.build), "--", *command],
            capture_output=True,
            text=True,
        )

    def test_runs_in_copy_with_literal_arguments_and_preserves_status(self):
        code = (
            "from pathlib import Path; import sys; "
            "assert sys.argv[1:] == ['with spaces', '', 'echo; literal']; "
            "assert Path('fixture.txt').read_text() == 'source'; "
            "Path('fixture.txt').write_text('changed'); "
            "raise SystemExit(7)"
        )
        result = self.run_command(sys.executable, "-c", code, "with spaces", "", "echo; literal")
        self.assertEqual(result.returncode, 7, result.stderr)
        self.assertEqual((self.build / "fixture.txt").read_text(encoding="utf-8"), "source")

    @unittest.skipUnless(shutil.which("go"), "Go is not installed")
    def test_go_discovers_staged_workspace_instead_of_inheriting_gowork(self):
        (self.build / "go.mod").write_text("module example.test/workspace\n\ngo 1.23.0\n", encoding="utf-8")
        workspace = self.build / "go.work"
        workspace.write_text("go 1.23.0\n\nuse .\n", encoding="utf-8")
        with patch.dict(os.environ, {"GOWORK": str(workspace)}):
            result = self.run_command("go", "env", "GOWORK")
        self.assertEqual(result.returncode, 0, result.stderr)
        staged_workspace = Path(result.stdout.strip())
        self.assertNotEqual(staged_workspace.resolve(), workspace.resolve())
        self.assertEqual(staged_workspace.parts[-2:], ("build", "go.work"))

    def test_reports_timeout(self):
        result = self.run_command(sys.executable, "-c", "import time; time.sleep(10)", timeout=1)
        self.assertEqual(result.returncode, 124)
        self.assertIn("timed out", result.stderr)

    def test_reports_missing_executable(self):
        result = self.run_command(str(self.build / "missing-executable"))
        self.assertEqual(result.returncode, 127)
        self.assertIn("executable not found", result.stderr)


if __name__ == "__main__":
    unittest.main()
