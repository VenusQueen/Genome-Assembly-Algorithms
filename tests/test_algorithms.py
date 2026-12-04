import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from shortestSS import overlap, shortest_superstring

class AssemblyTests(unittest.TestCase):
    def test_overlap(self):
        self.assertEqual(overlap("ATGC", "TGCA"), 3)
    def test_assembly(self):
        reads = ["ATGC", "TGCA", "GCAT"]
        assembled = shortest_superstring(reads)
        self.assertTrue(all(r in assembled for r in reads))
        self.assertEqual(len(assembled), 6)
    def test_empty(self):
        self.assertEqual(shortest_superstring([]), "")

if __name__ == "__main__":
    unittest.main()
