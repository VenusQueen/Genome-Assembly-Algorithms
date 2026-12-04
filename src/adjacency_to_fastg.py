import argparse
import re
from collections import defaultdict

def read_adjacency_list(filename):
    graph = defaultdict(list)
    nodes = set()
    with open(filename) as f:
        for number, line in enumerate(f, 1):
            if not line.strip():
                continue
            match = re.fullmatch(r"\(\s*([ACGTN]+)\s*,\s*([ACGTN]+)\s*\)", line.strip())
            if not match:
                raise ValueError(f"Malformed edge on line {number}")
            a, b = match.groups()
            if len(a) != len(b) or a[1:] != b[:-1]:
                raise ValueError(f"Invalid de Bruijn edge on line {number}")
            graph[a].append(b)
            nodes.update((a, b))
    if len({len(n) for n in nodes}) > 1:
        raise ValueError("Inconsistent node lengths")
    return graph, nodes

def reverse_complement(seq):
    return seq.translate(str.maketrans("ACGTN", "TGCAN"))[::-1]

def write_fastg(graph, nodes, output_file):
    ids = {n: f"NODE_{i}_length_{len(n)}_cov_1.0" for i,n in enumerate(sorted(nodes), 1)}
    incoming = defaultdict(set)
    for a in nodes:
        for b in graph.get(a, []):
            incoming[b].add(a)
    with open(output_file, "w") as f:
        for n in sorted(nodes):
            for reverse in (False, True):
                suffix = "'" if reverse else ""
                neighbors = incoming[n] if reverse else graph.get(n, [])
                targets = ",".join(ids[b] + suffix for b in sorted(set(neighbors)))
                header = ids[n] + suffix + (":" + targets if targets else "") + ";"
                f.write(">" + header + "\n" + (reverse_complement(n) if reverse else n) + "\n")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("input")
    p.add_argument("output")
    args = p.parse_args()
    graph, nodes = read_adjacency_list(args.input)
    write_fastg(graph, nodes, args.output)

if __name__ == "__main__":
    main()
