from pathlib import Path
import unittest

from replay import Event, replay, scenarios, as_script


class ReplayTests(unittest.TestCase):
    def test_ordered(self):
        last = scenarios()["ordered"][-1]
        self.assertEqual(last["fifo"], last["matched"])
        self.assertEqual(len(last["matched"]), 4)

    def test_swapped(self):
        last = scenarios()["swapped"][-1]
        self.assertTrue(all(a != b for _, a, b in last["fifo"]))
        self.assertEqual(sorted(row[1] for row in last["matched"]), [41, 42, 43, 44])

    def test_missing(self):
        last = scenarios()["missing"][-1]
        self.assertEqual(last["expired"], [["A", 42]])
        self.assertEqual(len(last["matched"]), 3)
        self.assertFalse(last["waiting"])

    def test_metadata_first_and_duplicate(self):
        events = [Event(2, "meta", "A", 5), Event(1, "meta", "A", 5),
                  Event(3, "video", "A", 5), Event(6, "video", "A", 5)]
        steps = replay(events)
        self.assertEqual(steps[-1]["matched"], [["A", 5, 5]])
        self.assertEqual(sum(s["action"] == "duplicate" for s in steps), 2)

    def test_different_channels(self):
        last = replay([Event(0, "meta", "A", 1), Event(1, "video", "B", 1)])[-1]
        self.assertEqual(last["matched"], [])
        self.assertEqual(last["fifo"], [])
        self.assertEqual(len(last["expired"]), 2)

    def test_boundary_does_not_reopen(self):
        steps = replay([Event(5, "video", "A", 3), Event(6, "video", "A", 3),
                        Event(15, "meta", "A", 3)], timeout_ms=10)
        self.assertEqual(steps[-1]["action"], "late")
        self.assertEqual(steps[-1]["expired"], [["A", 3]])
        self.assertFalse(steps[-1]["matched"])

    def test_static_replay_is_current(self):
        self.assertEqual(Path(__file__).with_name("traces.js").read_text(), as_script())

    def test_empty(self):
        self.assertEqual(replay([]), [])


if __name__ == "__main__":
    unittest.main()
