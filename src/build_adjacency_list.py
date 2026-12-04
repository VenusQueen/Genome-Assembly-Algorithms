import argparse

def build_edges(kmers):
    edges = set()
    k = None
    for raw in kmers:
        seq = raw.strip().upper()
        if not seq:
            continue
        if k is None:
            k = len(seq)
        if len(seq) != k or k < 2:
            raise ValueError("All k-mers must have the same length, at least 2")
        if set(seq) - set("ACGTN"):
            raise ValueError("Invalid DNA k-mer: " + seq)
        edges.add((seq[:-1], seq[1:]))
    return sorted(edges)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("input")
    p.add_argument("output")
    args = p.parse_args()
    with open(args.input) as f:
        edges = build_edges(f)
    with open(args.output, "w") as f:
        for a, b in edges:
            f.write(f"({a}, {b})\n")

if __name__ == "__main__":
    main()
