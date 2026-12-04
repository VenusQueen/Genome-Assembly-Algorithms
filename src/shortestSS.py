import sys

def read_fasta(filename):
    reads = []
    current = ""
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if line.startswith(">"):
                if current:
                    reads.append(current)
                    current = ""
            else:
                current += line
        if current:
            reads.append(current)
    return reads

def overlap(a, b, min_length=1):
    start = 0
    while True:
        start = a.find(b[:min_length], start)
        if start == -1:
            return 0
        if b.startswith(a[start:]):
            return len(a) - start
        start += 1

def remove_contained(reads):
    unique_reads = sorted(set(reads))
    return [read for read in unique_reads if not any(read != other and read in other for other in unique_reads)]

def shortest_superstring(reads):
    reads = remove_contained(reads)
    if not reads:
        return ""
    while len(reads) > 1:
        best_i, best_j, best_overlap = 0, 1, -1
        for i in range(len(reads)):
            for j in range(len(reads)):
                if i == j:
                    continue
                current_overlap = overlap(reads[i], reads[j])
                if current_overlap > best_overlap:
                    best_overlap, best_i, best_j = current_overlap, i, j
        merged = reads[best_i] + reads[best_j][best_overlap:]
        reads = remove_contained([r for k, r in enumerate(reads) if k not in (best_i, best_j)] + [merged])
    return reads[0]

def write_fasta(sequence, filename):
    with open(filename, "w") as file:
        file.write(">shortest_superstring\n")
        for i in range(0, len(sequence), 80):
            file.write(sequence[i:i+80] + "\n")

def main():
    if len(sys.argv) != 3:
        print("Usage: python shortestSS.py input.fasta output.fasta")
        sys.exit(1)
    write_fasta(shortest_superstring(read_fasta(sys.argv[1])), sys.argv[2])

if __name__ == "__main__":
    main()
