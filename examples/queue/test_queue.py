import unittest

from tasks import pending


class QueueTests(unittest.TestCase):
    def test_preserves_order_and_skips_completed_tasks(self):
        rows = [{"id": n, "done": n == 2} for n in (3, 2, 1)]
        self.assertEqual([t["id"] for t in pending(rows)], [3, 1])


if __name__ == "__main__":
    unittest.main()
