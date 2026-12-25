# Mixed differences extend the theorem of Marosi and GPT on the Ehrhart suffix-swap conjecture of Lee, Vindas-Meléndez and Wang

**Authors:** Haobo Ma, Wenlin Zhang

We extend the single-swap theorem of Marosi and GPT (2026, p. 1) on the Ehrhart suffix-swap conjecture of Lee, Vindas-Meléndez and Wang (arXiv:2411.18695v2, §5, Conjecture 5.3, p. 29) to mixed differences by decomposing linear extensions into intervals. At each selected cut we subtract the value for unequal letters from that for equal letters. Start a new group whenever successive cut indices differ by at least three. For r ≥ 1 groups, every nonzero mixed difference in dimension d has strictly positive coefficients in degrees 1 through d after translating t to t+r-1. This integer shift is sharp. For one cut we determine the minimum gain in h* and all equality cases.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25616999](https://doi.org/10.5281/zenodo.25616999)
- Concept DOI: [https://doi.org/10.5281/zenodo.25616998](https://doi.org/10.5281/zenodo.25616998)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [ehrhart-suffix-swap](https://mathesis-omega-research.apps.chrono-ai.fun/papers/ehrhart-suffix-swap?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Mixed differences extend the theorem of Marosi and GPT on the Ehrhart suffix-swap conjecture of Lee, Vindas-Meléndez and Wang. Mathesis, version 1. https://doi.org/10.5281/zenodo.25616999

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee0e026ae35bb899d295677dc4877a47e0188d00/D5/S3/Combinatorics/Geometry/Ehrhart/SnakeSuffixSwapRefutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee0e026ae35bb899d295677dc4877a47e0188d00/D5/S3/Combinatorics/Geometry/Ehrhart/SnakeSuffixSwapRefutation.lean) | No public receipt |
| Lemma (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee0e026ae35bb899d295677dc4877a47e0188d00/D5/S3/Combinatorics/Geometry/Ehrhart/SnakeSuffixSwapRefutation.lean) | No public receipt |
| Theorem (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee0e026ae35bb899d295677dc4877a47e0188d00/D5/S3/Combinatorics/Geometry/Ehrhart/SnakeSuffixSwapRefutation.lean) | No public receipt |
| Theorem (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee0e026ae35bb899d295677dc4877a47e0188d00/D5/S3/Combinatorics/Geometry/Ehrhart/SnakeSuffixSwapRefutation.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee0e026ae35bb899d295677dc4877a47e0188d00/D5/S3/Combinatorics/Geometry/Ehrhart/SnakeSuffixSwapRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
