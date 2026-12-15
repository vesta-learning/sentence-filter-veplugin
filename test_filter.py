import json
from pathlib import Path
import subprocess
import sys
import unittest

from main import contains


class FilterTest(unittest.TestCase):
    def test_protocol(self):
        texts = Path("examples/demo.srt").read_text().splitlines()[2::4]
        rows = [dict(id=i, text=t) for i, t in enumerate(texts, 1)]
        cases = [
            (dict(term="train"), [1, 3]),
            (dict(term="train", sensitive=True), [1]),
            (dict(term="train", exclude=True), [2, 4]),
            (dict(term=" ", exclude=True), [1, 2, 3, 4]),
            (dict(term=".*"), []),
        ]
        calls = [("initialize", {}), ("render", dict(screen="contains", locale="it"))]
        calls.extend(("flashcards.filter", dict(id="contains", sentences=rows, values=v))
                     for v, _ in cases)
        calls.append(("shutdown", {}))
        data = "".join(json.dumps(dict(jsonrpc="2.0", id=i, method=m, params=p)) + "\n"
                       for i, (m, p) in enumerate(calls, 1))
        output = subprocess.run([sys.executable, "main.py"], input=data, text=True,
                                capture_output=True, timeout=5, check=True)
        replies = [json.loads(line)["result"] for line in output.stdout.splitlines()]
        self.assertIn("Testo da cercare", str(replies[1]))
        for i, (_, expected) in enumerate(cases, 2):
            self.assertEqual(replies[i]["results"],
                             [dict(id=j, include=j in expected) for j in range(1, 5)])

    def test_unicode_and_spaces(self):
        rows = [dict(text="Straße\n  Cafe\u0301")]
        self.assertEqual(contains(rows, None, dict(term="STRASSE café")), [True])
