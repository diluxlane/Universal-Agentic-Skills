"""Registry and routing tests. Standard library only."""
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import router  # noqa: E402


class TestRegistry(unittest.TestCase):
    def test_validator_passes(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "validate.py")],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("RESULT: PASS", r.stdout)

    def test_registry_paths_exist(self):
        reg = json.load(open(os.path.join(ROOT, "registry", "skills.json"), encoding="utf-8"))
        for e in reg["skills"]:
            self.assertTrue(os.path.exists(os.path.join(ROOT, e["path"])), e["path"])

    def test_routing_top_five_recall(self):
        """Historical comparison point, not a top-1 metric.

        Top-five recall: over 10 prompts with 26 expected selections between them,
        does the expected skill appear anywhere in the returned shortlist. Measured
        2026-12-10 before the router rewrite: 13 of 26 (0.50). After the rewrite:
        13 of 26 (0.50) - held, not improved, on this suite. Plan coverage (every
        expected skill present) went from 3 of 10 to 4 of 10.

        This number says nothing about whether the FIRST suggestion was right; that
        is what test_routing_top1 measures. The floor below fails a change that
        makes recall worse.

        Measured 2026-12-26 after eight video-production skills joined the tree
        (87 skills): 12 of 26 (0.46). The same 12 of 26 is what a tree of 82
        skills measured, so the eight did not move recall; the earlier drop from
        13 to 12 came with the three skills added on 2026-12-25. Growth dilutes a
        fixed top-five shortlist, which is why the floor is pinned to the figure
        measured today and top-1 stays the strict metric.
        """
        cases = [json.loads(l) for l in
                 open(os.path.join(ROOT, "evaluations", "routing-cases.jsonl"), encoding="utf-8")]
        expected = 0
        found = 0
        violations = []
        for c in cases:
            got = router.route(c["request"])["selected"]
            expected += len(c["expect_selected"])
            found += sum(1 for s in c["expect_selected"] if s in got)
            violations += [(c["request"], s) for s in c["expect_not_selected"] if s in got]
        recall = found / expected
        print("\n  top-five recall: %.2f (%d/%d), exclusion violations %d"
              % (recall, found, expected, len(violations)))
        self.assertEqual(violations, [], "a skill matched an exclusion condition")
        self.assertGreaterEqual(recall, 0.46, "top-five recall regressed below the recorded figure")

    def test_routing_top1(self):
        """Strict top-1 routing: is the FIRST suggestion the declared target?

        evaluations/top1-cases.jsonl holds 40 prompts, each with one predeclared
        primary target. Measured 2026-12-10 after the router rewrite: 38 of 40
        correct first selections, zero forbidden skills in the shortlist.

        Honest caveat, and it is a real one: the suite and the routing cues were
        written by the same author, so this is an in-sample number. It is a
        regression guard and a floor, not independent evidence of routing quality.
        """
        cases = [json.loads(l) for l in
                 open(os.path.join(ROOT, "evaluations", "top1-cases.jsonl"), encoding="utf-8")]
        hits = 0
        misses = []
        for c in cases:
            got = router.route(c["request"])["selected"]
            if got and got[0] == c["expect_top1"]:
                hits += 1
            else:
                misses.append((c["request"], c["expect_top1"], got[0] if got else None))
        rate = hits / len(cases)
        print("\n  top-1: %.2f (%d/%d)" % (rate, hits, len(cases)))
        for m in misses:
            print("    miss:", m)
        self.assertGreaterEqual(rate, 0.85, "top-1 routing regressed below the recorded floor")

    def test_plan_orders_dependencies_first(self):
        """A shortlist becomes a plan: a required skill must not come after its dependent."""
        r = router.route("build a landing page for a bakery with motion")
        plan = r["plan"]
        self.assertEqual(sorted(s["skill"] for s in plan), sorted(r["selected"]),
                         "the plan must cover exactly the shortlist")
        pos = {s["skill"]: s["step"] for s in plan}
        reg = {e["id"]: e for e in json.load(
            open(os.path.join(ROOT, "registry", "skills.json"), encoding="utf-8"))["skills"]}
        for sid in pos:
            for req in reg[sid].get("requires", []):
                if req in pos:
                    self.assertLess(pos[req], pos[sid],
                                    "%s must run before %s" % (req, sid))

    def test_router_is_side_effect_free(self):
        before = sorted(os.listdir(ROOT))
        router.route("build a landing page")
        self.assertEqual(before, sorted(os.listdir(ROOT)))


if __name__ == "__main__":
    unittest.main()
