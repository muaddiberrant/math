# [Computable satisfiability at the Hall bound and universality on one cubic graph](paper.pdf)

[M0090](../../CONTENTS.md#m0090) · Preprint · 1 January 2027

**Computability and mathematical logic** · These papers study when infinite problems have computable solutions and how algorithms convert solutions of one problem into solutions of another.

## Abstract

For computably presented countable formulas with exactly $k$ distinct variables per clause and occurrence cap $1 \le d \le k$, the paper proposes a classification of computable satisfiability.

With complete incidence lists in both directions, a uniform solution procedure exists except at $(k,d)=(2,2)$ and $(3,3)$, where some satisfiable formulas have no computable solution. On one connected cubic incidence graph, changing literal signs encodes almost inclusion of computably enumerable sets under three comparisons of solution difficulty. Every signing in the family has the same sign counts per variable and the same computable approximation with a prescribed error bound on connected samples.

The classification concerns computability on infinite inputs. ChatGPT generated the mathematical arguments, manuscript and checks. Lean covers two finite lemmas in Section 10. The main theorems are proofs by hand. Internal AI review only. No independent human peer review or priority claim.

## Verification

- **Lean** · Selected statements · [Reproduction](../../lean/README.md)
- Compiled · [SATThreshold](../../lean/STATEMENTS.md#satthreshold)
- [Finite checks and commands](../../checks/README.md) · [computable_sat.py](../../checks/computable_sat.py), [cubic_sat.py](../../checks/cubic_sat.py)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
