import sys
import re
from collections import defaultdict

def read_adjacency_list(filename):
    graph = defaultdict(list)
    nodes = set()
    pattern = re.compile(r"\(([^,]+),\s*([^)]+)\)")
    with open(filename, "r") as file:
        for line in file:
            match = pattern.match(line.strip())
            if match:
                source, target = match.groups()
                graph[source].append(target)
                nodes.update([source, target])
    return graph, nodes

def write_fastg(graph, nodes, output_file):
    sorted_nodes = sorted(nodes)
    node_ids = {node: f"NODE_{i+1}_length_{len(node)}_cov_1.0" for i, node in enumerate(sorted_nodes)}
    with open(output_file, "w") as out:
        for node in sorted_nodes:
            outgoing = sorted(set(graph[node]))
            if outgoing:
                connections = ",".join(node_ids[target] + "'" for target in outgoing)
                out.write(f">{node_ids[node]}:{connections};\n")
            else:
                out.write(f">{node_ids[node]};\n")
            out.write(node + "\n")

def main():
    if len(sys.argv) != 3:
        print("Usage: python adjacency_to_fastg.py adjacency_list.txt adjacency_list.fastg")
        sys.exit(1)
    graph, nodes = read_adjacency_list(sys.argv[1])
    write_fastg(graph, nodes, sys.argv[2])

if __name__ == "__main__":
    main()
