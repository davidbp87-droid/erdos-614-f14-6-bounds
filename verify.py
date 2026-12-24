#!/usr/bin/env python3
"""Independent standard-library verifier for the Erdős #614 package.

Checks the explicit 63-edge graph on 14 vertices directly from the
definition (every 8 vertices induce maximum degree at least 6),
the averaging lower-bound arithmetic, and negative controls.
"""
import itertools
import json
import os
import sys


def bad_sets(n, k, edges):
    adj = {v: set() for v in range(n)}
    for a, b in edges:
        assert 0 <= a < b < n
        adj[a].add(b)
        adj[b].add(a)
    bad = []
    for S in itertools.combinations(range(n), k + 2):
        Sset = set(S)
        if max(len(adj[v] & Sset) for v in S) < k:
            bad.append(S)
    return bad


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "witness.json")) as fh:
        W = json.load(fh)
    n, k, edges = W["n"], W["k"], [tuple(e) for e in W["edges"]]
    assert (n, k) == (14, 6)
    assert len(edges) == 63 and len(set(edges)) == 63
    bad = bad_sets(n, k, edges)
    print(f"witness: n={n} k={k} edges={len(edges)} bad 8-sets={len(bad)}")
    assert not bad

    # Averaging lower bound: deleting any vertex of a valid graph on
    # 14 vertices leaves a valid graph on 13 vertices, so with the
    # cited exact f(13,6) = 50, m - d_v >= 50 for all v; summing,
    # 12m >= 14*50, m >= ceil(700/12) = 59.
    import math
    lb = math.ceil(14 * 50 / 12)
    print(f"averaging lower bound: ceil(14*50/12) = {lb}")
    assert lb == 59

    # Negative controls.
    controls = {
        "empty graph": [],
        "63-edge witness minus one edge": edges[:-1],
        "cycle C14": [(i, (i + 1) % 14) if i < 13 else (0, 13) for i in range(14)],
        "complete bipartite K7,7 (49 edges)":
            [(a, b) for a in range(7) for b in range(7, 14)],
    }
    for name, E in controls.items():
        E = [tuple(sorted(e)) for e in E]
        b = bad_sets(n, k, E)
        print(f"negative control {name}: edges={len(E)} bad 8-sets={len(b)} rejected={bool(b)}")
        assert b, name

    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
