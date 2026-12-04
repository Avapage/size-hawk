import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from sizehawk.core import largest_in_tree, Entry


class HawkTest(unittest.TestCase):
    def test_largest_first(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "small.txt"), "wb") as fh:
                fh.write(b"x" * 10)
            with open(os.path.join(tmp, "big.bin"), "wb") as fh:
                fh.write(b"x" * 5000)
            top = largest_in_tree(tmp, 2)
            self.assertEqual(top[0].path, "big.bin")
            self.assertEqual(top[0].size, 5000)

    def test_skip_dirs_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "node_modules"))
            with open(os.path.join(tmp, "node_modules", "huge.js"), "wb") as fh:
                fh.write(b"x" * 99999)
            with open(os.path.join(tmp, "a.txt"), "wb") as fh:
                fh.write(b"x")
            top = largest_in_tree(tmp, 5)
            self.assertTrue(all("node_modules" not in e.path for e in top))

    def test_human_sizes(self):
        self.assertEqual(Entry("x", 500).human, "500.0 B")
        self.assertTrue(Entry("x", 5 * 1024 * 1024).human.endswith("MB"))


if __name__ == "__main__":
    unittest.main()
