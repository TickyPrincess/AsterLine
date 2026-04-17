from __future__ import annotations

import unittest
from contextlib import redirect_stdout
from io import StringIO

from asterline.__main__ import main


class TestCLI(unittest.TestCase):
    def run_cli(self, *args: str) -> tuple[int, str]:
        buffer = StringIO()
        with redirect_stdout(buffer):
            code = main(list(args))
        return code, buffer.getvalue()

    def test_roadmap_command_prints_stages(self) -> None:
        code, output = self.run_cli("roadmap")

        self.assertEqual(code, 0)
        self.assertIn("AsterLine Roadmap", output)
        self.assertIn("1. Foundations", output)
        self.assertIn("4. Production", output)

    def test_check_command_reports_ready_environment(self) -> None:
        code, output = self.run_cli("check")

        self.assertEqual(code, 0)
        self.assertIn("AsterLine Environment Check", output)
        self.assertIn("Environment check complete", output)


if __name__ == "__main__":
    unittest.main()
