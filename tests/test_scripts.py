#!/usr/bin/env python3
"""Run with: python3 -m unittest discover tests"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "ai-fluency-check" / "scripts"))
import sample_chats  # noqa: E402
import score  # noqa: E402


def write_lines(path, records):
    path.parent.mkdir(parents=True)
    path.write_text("\n".join(json.dumps(r) for r in records) + "\nnot json\n")


class Sampler(unittest.TestCase):
    def test_redacts(self):
        # Made-up values, assembled so they do not trip secret scanners.
        secrets = ["sk-" + "ant-api03-" + "a1B2" * 8, "ghp_" + "x" * 36, "hunter2hunter2",
                   "jo@example.com", "10.1.2.3", "/Users/jo", "4111 1111 1111 1111"]
        text = "key {} gh {} password={} mail {} host {} file {}/a card {}".format(*secrets)
        cleaned = sample_chats.redact(text)
        for secret in secrets:
            self.assertNotIn(secret, cleaned)

    def test_keeps_only_typed_text(self):
        with tempfile.TemporaryDirectory() as home:
            user = {"type": "user", "cwd": "/x/shop", "timestamp": "2026-01-02T00:00:00Z"}
            write_lines(Path(home, ".claude/projects/p/a.jsonl"), [
                {**user, "message": {"content": "check that figure"}},
                {**user, "message": {"content": "tool output"}, "toolUseResult": {"a": 1}},
                {**user, "message": {"content": "injected"}, "isMeta": True},
                {**user, "message": {"content": "from a bot"}, "origin": {"kind": "task-notification"}},
                {**user, "message": {"content": "<command-name>/x</command-name>"}},
                {"type": "assistant", "message": {"content": "reply"}},
            ])
            write_lines(Path(home, ".codex/sessions/2026/b.jsonl"), [
                {"payload": {"cwd": "/x/api"}},
                {"payload": {"type": "message", "role": "user",
                             "content": [{"type": "input_text", "text": "plan it first"}]}},
            ])
            found = list(sample_chats.local_sessions(Path(home)))
        self.assertEqual([s["messages"] for s in found], [["check that figure"], ["plan it first"]])

    def test_exports(self):
        data = [
            {"name": "a", "chat_messages": [{"sender": "human", "text": "hi"},
                                            {"sender": "assistant", "text": "no"}]},
            {"title": "b", "create_time": 0, "mapping": {
                "1": {"message": {"author": {"role": "user"}, "content": {"parts": ["yo"]}}},
                "2": {"message": None}}},
        ]
        with tempfile.TemporaryDirectory() as d:
            path = Path(d, "conversations.json")
            path.write_text(json.dumps(data))
            self.assertEqual([s["messages"] for s in sample_chats.export(path)], [["hi"], ["yo"]])


class Output(unittest.TestCase):
    def test_results_folder_ignores_itself(self):
        with tempfile.TemporaryDirectory() as d:
            sample_chats.prepare(Path(d, "results", "ai-fluency"))
            self.assertEqual(Path(d, "results/ai-fluency/.gitignore").read_text(), "*\n")
            sample_chats.prepare(Path(d, "elsewhere"))
            self.assertFalse(Path(d, "elsewhere/.gitignore").exists())


class Score(unittest.TestCase):
    def report(self, rows):
        ids = [f"{p}-{n}" for p, (_, size) in score.DIMENSIONS.items() for n in range(1, size + 1)]
        return "\n".join(f"| {i} | {rows.get(i, 'built-in | solid')} | x |" for i in ids)

    def test_sums(self):
        result = score.score(self.report({"DIL-1": "not-seen | -", "DIL-2": "evidenced | partial",
                                          "DIL-3": "no-opportunity | -"}))
        self.assertEqual(result["Diligence"], (50, 3, 4))
        self.assertEqual(result["Delegation"][0], 100)

    def test_thin_evidence_has_no_score(self):
        rows = {f"DSC-{n}": "no-opportunity | -" for n in (1, 2, 3)}
        result = score.score(self.report(rows))
        self.assertIsNone(result["Discernment"][0])
        self.assertIsNone(result["Overall"][0])


if __name__ == "__main__":
    unittest.main()
