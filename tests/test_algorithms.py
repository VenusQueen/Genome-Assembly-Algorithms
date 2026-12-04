import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from shortestSS import overlap, shortest_superstring
from build_adjacency_list import build_edges
from adjacency_to_fastg import read_adjacency_list, write_fastg, reverse_complement

class AssemblyTests(unittest.TestCase):
    def test_overlap(self):
        self.assertEqual(overlap("ATGC", "TGCA"), 3)
    def test_no_overlap(self):
        self.assertEqual(overlap("AAA", "CCC"), 0)
    def test_assembly(self):
        reads = ["ATGC", "TGCA", "GCAT"]
        result = shortest_superstring(reads)
        self.assertTrue(all(r in result for r in reads))
        self.assertEqual(len(result), 6)
    def test_empty(self):
        self.assertEqual(shortest_superstring([]), "")
    def test_containment(self):
        self.assertEqual(shortest_superstring(["ATGC", "TG", "ATGC"]), "ATGC")
    def test_edges(self):
        self.assertEqual(build_edges(["ATGC", "TGCA", "ATGC"]), [("ATG","TGC"),("TGC","GCA")])
    def test_bad_kmers(self):
        for reads in (["ATGC","AT"], ["A"], ["ATX"]):
            with self.assertRaises(ValueError):
                build_edges(reads)
    def test_reverse_complement(self):
        self.assertEqual(reverse_complement("ATGCN"), "NGCAT")
    def test_fastg(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "edges.txt"
            p.write_text("(ATG, TGC)\n")
            g,n = read_adjacency_list(p)
            out = Path(d) / "graph.fastg"
            write_fastg(g,n,out)
            s = out.read_text()
            a,b = "NODE_1_length_3_cov_1.0","NODE_2_length_3_cov_1.0"
            self.assertIn(f">{a}:{b};\nATG\n", s)
            self.assertIn(f">{b}':{a}';\nGCA\n", s)
            self.assertIn(f">{a}';\nCAT\n", s)
    def test_invalid_edge(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "edges.txt"
            p.write_text("(AAA, CCC)\n")
            with self.assertRaises(ValueError):
                read_adjacency_list(p)

if __name__ == "__main__":
    unittest.main()
