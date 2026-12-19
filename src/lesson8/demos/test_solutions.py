"""Проверка консольного ввода и вывода всех семи решений."""

import subprocess
import sys
import unittest

from demo import EXTRA, TASKS


class PresentationTests(unittest.TestCase):
    def check_case(self, key, data, expected):
        path = TASKS[key][0].__file__
        with self.subTest(task=key, data=data):
            run = subprocess.run(
                [sys.executable, "-X", "utf8", path],
                input=data + "\n", encoding="utf-8", capture_output=True, timeout=10,
            )
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertEqual(run.stdout.rstrip("\n"), expected)

    def test_slides(self):
        for key, (_, _, data, expected) in TASKS.items():
            self.check_case(key, data, expected)

    def test_extra(self):
        for key, (_, data, expected) in EXTRA.items():
            self.check_case(key, data, expected)

    def test_boundaries(self):
        cases = [
            ("A", "3 4\n4 4 4", "3"),
            ("A", "1 0\n1", "-1"),
            ("B", "3 0", "1"),
            ("B", "4 3\n1 2\n3 4\n4 3", "-1"),
            ("B", "3 3\n2 3\n1 2\n1 2", "3"),
            ("C", "5\nADD -2\nADD -2\nPOP\nMAX\nPOP", "-2\n-2\n-2"),
            ("C", "1\nADD 42", ""),
            ("D", "2 0\n3 5", "0"),
            ("D", "1 9\n3", "3"),
            ("E", "1 0", "0"),
            ("E", "3 4\n1 1 0\n1 2 9\n1 2 2\n2 3 3", "5"),
            ("F", "0", ""),
            ("F", "2\n1000000000 0", "0 1000000000"),
            ("G", "\n", "0"),
            ("G", "слово\nслово", "0"),
            ("G", "кот\nкот ", "1"),
        ]
        for case in cases:
            self.check_case(*case)


if __name__ == "__main__":
    unittest.main()
