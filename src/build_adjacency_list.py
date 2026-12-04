import sys

def main():
    if len(sys.argv) != 3:
        print("Usage: python build_adjacency_list.py input_kmers.txt adjacency_list.txt")
        sys.exit(1)
    input_file, output_file = sys.argv[1:]
    edges = set()
    with open(input_file, "r") as file:
        for line in file:
            kmer = line.strip()
            if kmer:
                prefix = kmer[:-1]
                suffix = kmer[1:]
                edges.add((prefix, suffix))
    with open(output_file, "w") as out:
        for prefix, suffix in sorted(edges):
            out.write(f"({prefix}, {suffix})\n")

if __name__ == "__main__":
    main()
