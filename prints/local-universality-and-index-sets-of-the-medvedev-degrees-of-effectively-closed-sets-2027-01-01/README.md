# [Local universality and index sets of the Medvedev degrees of effectively closed sets](paper.pdf)

[Prints](../README.md) · Prepared from [M0091](../../CONTENTS.md#m0091) · 1 January 2027

## Result

Let $\mathcal P_s$ be the lattice of Medvedev degrees of nonempty effectively closed subsets of Cantor space. Theorem 1.1 states that every nontrivial open interval of $\mathcal P_s$ contains the countable atomless Boolean algebra as a sublattice, and hence every countable distributive lattice. The proof takes Sections 3 and 4, about four pages.

Theorem 1.2 extends this to every distributive lattice with computable operations and a $\Sigma^0_3$ order. In particular $\mathcal P_s$ embeds into each of its nontrivial open intervals by a computable map on indices.

The second part shows that a partial function computable in the second jump, with values in indices of nonempty effectively closed sets, has a total computable version modulo Medvedev equivalence. Consequences are the $\Sigma^0_3$-completeness of having the largest degree, independent control of the two comparisons with an interior degree, and intervals that avoid a given uniform sequence of degrees.

## Credit

Binns and Simpson [conjectured in 2004](https://doi.org/10.1007/s00153-003-0195-x) that the free Boolean algebra on countably many generators embeds into $\mathcal P_s$, and proved this for Muchnik degrees. Simpson [recorded in 2005](https://doi.org/10.2178/bsl/1107959497) that the case of $\mathcal P_s$ remained open. Cole [embedded the free distributive lattice](https://doi.org/10.1007/s00153-007-0062-2) in every nontrivial interval. Pallen [proved](https://arxiv.org/abs/2610.32522v1) that equality to each degree below the largest is $\Sigma^0_3$-complete and that incomparability with an interior degree is $\Pi^0_3$-complete. The second part answers the three open questions of that paper. The literature search made for the review of M0091 found no earlier proof of Theorem 1.1.

## What differs from M0091

- The Boolean algebra comes first, with a short proof that does not use the construction for general ideals.
- The priority construction is written out stage by stage, with the rule for initializing cancelled requirements again and the trivial test at height zero.
- The hypothesis of Theorem 1.2 is stated exactly.
- The uniformity of the embedding and of the endpoints in Corollary 8.4 is proved. M0091 only asserted it.
- M0091 said that Binns and Simpson asked a question. They stated a conjecture. The year of Cole’s paper is corrected to 2008, and results already proved by Pallen are credited and not proved again.
- The general completeness statement for degree-invariant $\Sigma^0_3$ properties is omitted. The derivation from Selivanov’s theorem is a remark, marked as a sketch.

The remaining arguments are those of M0091, with small changes in wording.

## Verification

The paper contains no computations, so there is no program to run. There is no Lean proof.

AI systems generated the mathematics and text, with ChatGPT for M0091 and Claude for this edition. Review has been by AI systems only. One AI referee read every proof of M0091 and reported no error. A second AI referee read the new and changed passages of this edition and reported no serious error. Its corrections to statements and wording are incorporated and have not been refereed again. There has been no independent human peer review and no claim of priority is made. The statements cited from Selivanov’s paper were not checked against it. No proof depends on them.

## Files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
