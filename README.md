# Erdős Problem #614 — bounds 59 ≤ f(14,6) ≤ 63

## Correction / follow-up (2026-12-25)

Correction / follow-up (2026-12-25, review): the small-value table of Zenodo record 25072443 (Shmalo, 10 December 2026, 'Erdos Problem 614 for fixed k: orders of growth, the case k=5, and small values') was re-checked on 25 December 2026. Its abstract states that f(n,k) is computed exactly for small n, but the table itself is inside the PDF (erdos614.pdf) and was not accessible in text form through search or the record page, so we still cannot confirm or exclude that f(14,6) is already determined there. The bounds 59 <= f(14,6) <= 63 below are correct as verified; any novelty is subject to that table.

Erdős Problem #614 asks to determine f(n,k), the least number of
edges in an n-vertex graph in which every k+2 vertices induce a
subgraph with maximum degree at least k. Exact values are known for
n ≤ 2k+1 (formula (n−k−1)(n+k−2)/2 for k+2 ≤ n ≤ 2k and
k(3k−1)/2 − 1 for n = 2k+1; verified submission reviewed
22 December 2026, https://www.erdosproblemaday.com/submission/49pmyv,
with Lean proof). The first case beyond that range for k = 6 is
n = 14 = 2k+2. This note bounds it.

## Result

    59 ≤ f(14,6) ≤ 63.

The previously available upper bound from the general construction
(Proposition B of submission
https://www.erdosproblemaday.com/submission/ztyj4j, reviewed
22 December 2026) is f(14,6) ≤ 64. The explicit 63-edge graph in
`witness.json` improves this by one. Whether f(14,6) ≤ 62 is left
open here (CP-SAT/SAT searches at 62 did not finish within the time
budget; see `logs/search.log`).

## Proof

Upper bound: the graph in `witness.json` has 63 edges on 14 vertices
and every 8 vertices induce maximum degree at least 6; this is
checked directly from the definition by `verify.py`.

Lower bound: deleting any vertex of a valid graph on 14 vertices
leaves a valid graph on 13 vertices, which has at least
f(13,6) = 6·17/2 − 1 = 50 edges (cited exact value at n = 2k+1).
If the 14-vertex graph has m edges and degrees d_v, then
m − d_v ≥ 50 for every v; summing over the 14 vertices gives
12m ≥ 14·50 = 700, so m ≥ ⌈700/12⌉ = 59.

## Verification

`python3 verify.py` (standard library only) checks the witness from
the definition over all C(14,8) = 3003 eight-sets, the averaging
arithmetic, and negative controls (empty graph, witness minus one
edge, C14, K_{7,7} must all be rejected). Output: `logs/verify.log`,
ending in `ALL CHECKS PASS`.

`search_cp.py` is the CP-SAT encoding that found the 63-edge graph
(OR-Tools; witness variables per 8-set). It is not needed for
verification.

## Novelty check

Searches on 24 December 2026 found exact values for n ≤ 2k+1
(submission 49pmyv), the general Proposition B upper bound giving
64 at (14,6) (submission ztyj4j), fixed-k growth orders and small
values in Zenodo record 25072443 (10 December 2026, abstract
inspected; its small-value table was not accessible in the search
index), and no determination or 63-edge bound for f(14,6). This is a
bounded search, not a proof that no earlier source exists; in
particular the small-value table of Zenodo 25072443 could contain
this case. The general problem #614 remains open; nothing here
bears on any prize (none is attached).

## Disclosure

Prepared with AI assistance (Muse (Meta) Spark 1.3, with adversarial
self-audit; no independent adversarial subagent review was available
in this run) at the authorisation of David Balsa, who did not
personally check the mathematics. Publication consent: yes. Not peer
reviewed. Partial finite result only — not a complete solution of
Erdős Problem #614 and not a prize claim.

Repository: https://github.com/davidbp87-droid/erdos-614-f14-6-bounds
