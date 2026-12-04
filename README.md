# Genome Assembly Algorithms

**Tasnim Ansari | M.S. Bioinformatics & Computational Biology | University of Maryland | BIOI621, Summer 2026**

## Overview

This coursework portfolio explores sequence reconstruction through two computational approaches: de Bruijn graphs and greedy shortest-superstring assembly. The Python implementations demonstrate how overlapping sequences can be represented as directed graphs and merged into candidate assemblies.

## Methods

- [De Bruijn graph construction](src/build_adjacency_list.py): represent each k-mer as an edge between its length-(k−1) prefix and suffix; remove duplicate edges.
- [FASTG conversion](src/adjacency_to_fastg.py): serialize the adjacency representation for graph visualization. Coverage is a placeholder of 1.0, not measured read depth. Forward edges are written without strand suffixes; reverse-complement records contain reversed edges with apostrophe suffixes. External Bandage compatibility remains to be checked.
- [Greedy superstring assembly](src/shortestSS.py): remove contained sequences and iteratively merge the pair with the longest suffix–prefix overlap. This is a heuristic, not a guarantee of the globally shortest superstring.

## Reproduce the examples

Python 3; no third-party packages required.

```bash
python src/build_adjacency_list.py examples/kmers.txt adjacency_list.txt
python src/adjacency_to_fastg.py adjacency_list.txt adjacency_list.fastg
python src/shortestSS.py examples/reads.fasta assembled.fasta
python -m unittest discover -s tests
```

The examples are synthetic, prepared for this portfolio. Open the FASTG output with Bandage for visual inspection. For the toy read set, a six-base superstring containing all three reads is expected.

## Implementation notes

The scripts are adapted from my coursework files for this portfolio. The superstring implementation now handles empty inputs and uses deterministic ordering; the accompanying ten regression tests cover assembly, input validation and strand-aware serialization. Test execution is tracked separately. The original assignment output files and screenshot are not included in this release. Graph construction assumes equal-length k-mers and does not preserve abundance. These educational algorithms are not production genome assemblers.

## Academic portfolio

[Tasnim Ansari — research website](https://venusqueen.github.io/) · [Comparative genome annotation](https://github.com/VenusQueen/Rainbow-Trout-Genome-Annotation)
