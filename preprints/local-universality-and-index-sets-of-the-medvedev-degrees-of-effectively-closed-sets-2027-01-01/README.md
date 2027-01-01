# [Local universality and index sets of the Medvedev degrees of effectively closed sets](paper.pdf)

[M0091](../../CONTENTS.md#m0091) · Preprint · 1 January 2027

**Computability and mathematical logic** · These papers study when infinite problems have computable solutions and how algorithms convert solutions of one problem into solutions of another.

## Abstract

The paper proposes a computable lattice embedding of every distributive lattice with computable operations and a $\Sigma^0_3$ presentation of its order into every nontrivial open interval of the Medvedev degrees of nonempty effectively closed subsets of Cantor space.

The construction preserves binary meets and joins. It places the countable atomless Boolean algebra, and hence every countable distributive lattice, in each such interval. A separate totalization argument gives index set results and independent control of the two comparisons with an interior degree. The paper addresses a conjecture of Binns and Simpson and three questions of Pallen, and discusses the connection with Selivanov’s precomplete numberings.

ChatGPT generated the arguments and manuscript. The AI use declaration identifies the contributions by section. Internal AI review only. No independent human peer review, formal verification or priority claim.

A self-contained edition is available as a [print](../../prints/local-universality-and-index-sets-of-the-medvedev-degrees-of-effectively-closed-sets-2027-01-01/README.md).

## Verification

- No associated Lean proof.

## Related work

- [M0090 · Computable satisfiability at the Hall bound and universality on one cubic graph](../../preprints/computable-satisfiability-at-the-hall-bound-and-universality-on-one-cubic-graph-2027-01-01/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
