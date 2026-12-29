import json
from pathlib import Path
import tempfile
import unittest

import spend


class SpendResponseTests(unittest.TestCase):
    def parse(self, records):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "rollout.jsonl"
            path.write_text("\n".join(json.dumps(row) for row in records))
            return spend.parse_rollout(path)

    def records(self):
        return [
            {"type": "session_meta", "payload": {"id": "root"}},
            {"type": "turn_context", "payload": {
                "turn_id": "task", "model": "gpt-6.1-sol", "effort": "medium"}},
        ]

    def test_many_responses_in_one_task_are_counted_and_priced(self):
        records = self.records()
        records += [{"type": "token_usage_record", "payload": {
            "turn_id": "task", "usage": {"input_tokens": 100, "output_tokens": 10}}}] * 100
        records.append({"type": "event_msg", "payload": {
            "type": "task_complete", "turn_id": "task"}})
        rollout = self.parse(records)
        bucket = next(iter(rollout.buckets.values()))
        self.assertEqual(len(bucket.turns), 1)
        self.assertEqual(bucket.responses, 100)
        self.assertEqual(bucket.usage.total_tokens, 11000)
        self.assertEqual(str(spend.estimate_cost(bucket.model, bucket.usage)), "0.03")
        report = spend.render_report(rollout, [rollout])
        self.assertIn("Task turns", report)
        self.assertIn("Responses: 100", report)
        self.assertIn("| $0.03 |", report)
        self.assertTrue(report.endswith("Estimated priced total: $0.03"))

    def test_cumulative_fallback_does_not_invent_response_count(self):
        records = self.records()
        records.append({"type": "event_msg", "payload": {
            "type": "token_count", "info": {"total_token_usage": {"input_tokens": 100}}}})
        rollout = self.parse(records)
        report = spend.render_report(rollout, [rollout])
        self.assertIn("unknown", report)
        self.assertIn("Responses: 0 (recorded only)", report)
        self.assertIn("Final cumulative `token_count`", report)

    def test_agent_without_usage_renders_waiting_row(self):
        rollout = self.parse([self.records()[0]])
        self.assertIn("| $0.00 | 0 | 0/0/0/0 | waiting |",
                      spend.render_report(rollout, [rollout]))

    def test_every_agent_gets_its_own_named_row(self):
        root = self.parse(self.records())
        root.title = "Nightly | debt (main)"
        tree = [root]
        for name in ("review_cal9", "backdoor_reads"):
            records = self.records()
            records[0]["payload"] = {
                "id": name, "parent_thread_id": "root", "agent_path": f"/root/{name}"}
            tree.append(self.parse(records))
        report = spend.render_report(root, tree)
        self.assertIn("| Agent | Model | Level |", report)
        self.assertIn("| Nightly \\| debt (main) | gpt-6.1-sol | medium |", report)
        self.assertIn("| review_cal9 | gpt-6.1-sol | medium |", report)
        self.assertIn("| backdoor_reads | gpt-6.1-sol | medium |", report)

    def test_forked_subagent_keeps_its_own_name_and_turns(self):
        root = self.parse(self.records())
        fork = self.parse([
            {"type": "session_meta", "payload": {
                "id": "child", "parent_thread_id": "root", "forked_from_id": "root",
                "agent_path": "/root/review_cal9"}},
            *self.records(),
            {"type": "event_msg", "payload": {"type": "task_complete", "turn_id": "task"}},
            {"type": "turn_context", "payload": {
                "turn_id": "own", "model": "gpt-6-luna", "effort": "medium"}},
            {"type": "token_usage_record", "payload": {
                "turn_id": "own", "usage": {"input_tokens": 100}}},
        ])
        spend.drop_inherited_turns([root, fork])
        self.assertEqual(fork.label, "review_cal9")
        self.assertEqual([(b.model, b.turns) for b in fork.buckets.values()],
                         [("gpt-6-luna", {"own"})])
        self.assertEqual([b.turns for b in root.buckets.values()], [{"task"}])

    def test_thread_names_use_latest_title_and_tolerate_missing_index(self):
        with tempfile.TemporaryDirectory() as directory:
            index = Path(directory) / "session_index.jsonl"
            self.assertEqual(spend.load_thread_names(index), {})
            index.write_text("\n".join(json.dumps({"id": "root", "thread_name": name})
                                       for name in ("first prompt", "Nightly debt")))
            self.assertEqual(spend.load_thread_names(index), {"root": "Nightly debt"})


if __name__ == "__main__":
    unittest.main()
