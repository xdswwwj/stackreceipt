"""Exercise both localized SRT checker widgets without opening a browser."""
from pathlib import Path
import shutil
import subprocess
import unittest


class SRTChecker(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "requires Node.js")
    def test_timing_and_export(self):
        subprocess.run(["node", str(Path(__file__).with_name("srt_check.mjs"))],
                       check=True, timeout=15)
