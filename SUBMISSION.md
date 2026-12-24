# Submission — Erdős Problem #614 (partial, finite case)

**Claim.** 59 ≤ f(14,6) ≤ 63, where f(n,k) is the least number of
edges in an n-vertex graph in which every k+2 vertices induce
maximum degree at least k. This is the first case beyond the exact
range n ≤ 2k+1 for k = 6. The upper bound improves by one the 64
from the general Proposition B construction (submission ztyj4j).
Whether f(14,6) ≤ 62 is left open. The general problem remains open.

**Proof sketch.** Upper: explicit 63-edge graph in `witness.json`,
checked over all 3003 eight-sets. Lower: deleting a vertex leaves a
valid 13-vertex graph with ≥ f(13,6) = 50 edges (cited exact value,
submission 49pmyv); averaging gives m ≥ ⌈14·50/12⌉ = 59.

**How to check.** `python3 verify.py` (standard library only)
checks the witness from the definition, the averaging arithmetic,
and negative controls. `search_cp.py` + `logs/search.log` document
the CP-SAT search; it is not part of the proof.

**Novelty.** Searches on 24 December 2026 found no determination of
f(14,6); the small-value table of Zenodo 25072443 was not accessible
in the search index and could contain this case. Bounded search,
not a proof of priority.

**Disclosure.** Produced with AI assistance (Muse (Meta) Spark 1.3,
with adversarial self-audit; no independent adversarial subagent
review was available in this run), authorised by David Balsa, who
did not personally check the mathematics. Publication consent: yes.
Not peer reviewed. Partial finite result, not a complete solution
of Erdős Problem #614 and not a prize claim.

— David Balsa <davidbp87@gmail.com>

Repository: https://github.com/davidbp87-droid/erdos-614-f14-6-bounds
