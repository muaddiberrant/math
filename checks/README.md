# Numerical checks

Run the Python scripts from this directory with assertions enabled, using Python 3.11 or later.

## Algebraic series as Laurent constant terms

[M0094](../CONTENTS.md#m0094) · Use the Python standard library.

~~~sh
python3 -B algebraic_ct.py
~~~

The program for Section 9 generates the interlacing cyclotomic pairs of degrees at most eight after removing common substitutions and the three infinite families. Of the 52 remaining pairs, 37 fail the test at one. For the other 15 the finite set of possible states empties within twelve rounds. The proof by root systems in Section 7 is independent of this calculation. The program does not implement the general recognition criterion or check the geometric proof.

## Euler factors from Taylor coefficients

[M0093](../CONTENTS.md#m0093) · Both programs use the Python standard library.

~~~sh
python3 -B sparse_curve.py
python3 -B sparse_binary.py
~~~

The first compares the formula at two points with direct counts for 25 good curve–prime pairs in genera two and three. It tests five genus and p-rank combinations, checks a pair over the field of order five with equal zeta numerators and distinct integral quotients, and perturbs a coefficient. Allow a few minutes for the cubic extensions.

The second verifies both rows of the small-field cutoff table by integer arithmetic. It checks ten curves over the field of order four and twelve choices of parameters and trace weights at a closed point over the field of order two. Omitting the Frobenius twist fails on four curves. Freezing the trace weights fails in six cases. The tests do not verify the general crystalline comparison or the higher-degree recovery theorem.

## Paired decoding for Muchnik splitting

[M0092](../CONTENTS.md#m0092) · Lemma 3. Run this command from the checks directory with Python 3.11 or later and assertions enabled.

~~~sh
python3 -B muchnik_streams.py
~~~

For each of four seeds, the program simulates 128 streams with seven-bit labels and tests all 8,128 unordered pairs. The decoder starts with the two prefixes through the first differing bit and the corresponding read positions. It recovers the remaining bits and final positions in 32,512 finite cases. The test uses simulated extensions. It does not verify the infinite oracle construction, avoidance or lattice embedding.

## Computable satisfiability

[M0090](../CONTENTS.md#m0090) · Both scripts use only the Python standard library.

~~~sh
python3 -B computable_sat.py
python3 -B cubic_sat.py
~~~

The first checks 4,064 width-two line assignments, 22,348 individual template positions, 165,776 second-join cases and the change of signs in an inactive replica. The second tests 788 finite truncations of the connected construction with 556,020 clauses in total. It checks occurrence counts at interior and boundary variables, signs, connectivity, path conditions, the error location and distances for active replicas. It sets the free source bit to one, which also works because all starting source bits are zero. The tests prescribe finite join outcomes. They do not establish the infinite classification or the preorder reduction.

## Medvedev degrees

[M0091](../CONTENTS.md#m0091) and the [print](../prints/local-universality-and-index-sets-of-the-medvedev-degrees-of-effectively-closed-sets-2027-01-01/README.md) prepared from it contain no computations and have no associated program.

## Pointed curves at a split degeneration

These three programs accompany [M0089](../CONTENTS.md#m0089). They use only the Python standard library. Run them from this directory.

~~~sh
python3 -B quartic_pencil.py
python3 -B curve_period_orders.py
python3 -B nodal_character.py 24
~~~

- The quartic certificate in Section 15 uses the gradient cubics of the pencil. The first program interpolates the weighted determinant modulo 1009. It checks all 31 coefficients after removing the central factor of order six, the nonzero leading coefficient 695 and the unit gcd with the derivative. A second minor checks a common residual factor of degree 21. The geometric conclusion also uses the monodromy argument in the paper.
- The second program computes Taylor series for the Gauss–Manin system in Section 13 at regular parameter values modulo 1000003. It compares the ranks for one sign choice and for the full set of signs with the two order formulas of Section 14 in 14 cases. With genus 1, two paths and degree 2 the covered rank is 6 and the signed ranks are 11 and 19.
- The third program tests the normalized exponential construction of Sections 5–7 on $y^2=(x^2-s)(1+x)$, with $z=y/x$ on the sheet specializing to $x=z^2-1$. It uses punctures at $z=2,-2$ and an endpoint approaching one puncture. Through order 24 it checks 3,524 rational coefficients of two exponential series. It compares the two node expansions with a Wronskian identity and a reciprocity identity. The finite calculations do not verify the general classification or the order formulas.

## Signed coset expansions

~~~sh
python3 -B coset_identities.py
python3 -B coset_example.py
~~~

The first program tests the quadratic kernel, tree identities, small examples and coefficient shifts in [M0086](../CONTENTS.md#m0086). The second reads [coset_example.json](coset_example.json), checks a dilation with matched pairs in 304,128 cells and rejects a change to the auxiliary data. The example tests the transfer construction. It does not enumerate the exceptional set.

## Moving integer slots

~~~sh
python3 -B short_certificates.py
~~~

For [M0085](../CONTENTS.md#m0085) the program checks the signed Hodge count with exact fractions in 6,720, 5,376 and 4,032 cells respectively. The negative control deletes two auxiliary pairs. The checks verify the inequalities used in the geometric argument.

## Two explicit rational diagonals

~~~sh
python3 -B christol_ninths.py
python3 -B degree_seven.py
python3 -B degree_seven.py --evaluate 2 -1 1 1/2
~~~

[M0081](../CONTENTS.md#m0081) checks the first thirteen terms and a changed numerator. To write a fresh copy use `python3 -B christol_ninths.py --output ninths-copy.json`. The [coefficient table](../preprints/an-explicit-three-variable-rational-diagonal-for-christols-ninths-2026-12-31/christol.json) has integer rows [i,j,k,c] for the monomial with coefficient c and exponents i,j,k. The SHA-256 of the JSON is 8edd42ac6c41be3da442ee3c12968023a44a93b81b2d7097169b1b9c3a7983fe.

The [print](../prints/an-explicit-rational-diagonal-for-christols-series-2027-01-01/README.md) prepared from M0081 has its own program, [verify.py](../prints/an-explicit-rational-diagonal-for-christols-series-2027-01-01/verify.py). It expands the polynomial identity used in that proof and can compare the trace with the coefficient table.

[M0082](../CONTENTS.md#m0082) tests finite Taylor expansions on the local branches. The last command evaluates the rank-four trace at a particular rational point. These tests do not establish the all-index identities.

## Frobenius and unitary tensors

~~~sh
python3 -B unitary_schur.py
python3 -B unitary_curve_jets.py
~~~

For [M0080](../CONTENTS.md#m0080), the first program checks 664 synthetic inverse steps on Schur lattices, including both exterior cubes. The second performs coefficient recursion from the actual triple-cover family at 11 through degree 1330. For twelve more cases at each of 17 and 23 run `python3 -B unitary_curve_jets.py --primes 17 23 --depth 2`. The tests give no uniform threshold on the good primes and do not certify the geometric or comparison theorems.

## Height three and exterior cubes

~~~sh
python3 -B height_three.py
python3 -B exterior_cube.py
~~~

For [M0078](../CONTENTS.md#m0078), the first program verifies the discriminant and Weierstrass change as polynomial identities, reconstructs the eight unit orderings, compares 128 coefficients and checks the conjugation step on 3,164 nonresonant pairs through denominator 72. For [M0079](../CONTENTS.md#m0079), the second program checks the two pencil witnesses, the fifteen crossings, the monodromy span and 42 period coefficients. Run with assertions enabled. Finite checks do not verify the cohomological arguments.

## Geometry of rational diagonals

~~~sh
python3 -B rank_four_surfaces.py
python3 -B abelian_widths.py
python3 -B ninths_covers.py
~~~

The ninths program in [M0077](../CONTENTS.md#m0077) tests the six Hodge rows, the five single and fifteen double collision possibilities, and 343 projected degree boxes. It checks 512 coefficients of the explicit rational control for the neighbouring upper list (1, 4, 7)/9. That control fails for (1, 4, 5)/9 even after matching the linear coefficient. These finite checks do not establish the geometric arguments or an explicit diagonal for Christol’s ninths.

For [M0076](../CONTENTS.md#m0076), the first program checks the four spectra and top Hodge slots, eight cyclic character shifts, 41 exact Taylor coefficients, 256 projected boxes, root orders through 150 and 385 specializations of the discriminant identity. For [M0077](../CONTENTS.md#m0077), the second counts 506 exterior-power cases in type A and 22 spin markings in type D, and computes the two exceptional width tables. The finite tests do not certify the geometric constructions or the arithmetic inputs of M0069.

## Hypergeometric Frobenius graphs

~~~sh
python3 -B hypergeometric_graphs.py
~~~

For [M0075](../CONTENTS.md#m0075), the standard-library program reconstructs ten two-level digit graphs. At each level it computes the complete surviving labels, the rectangular transition matrix and an invertible specialization of the return starting at a smallest level. The fixed labels have intersection of size one, whereas the smallest level sizes are 2, 3 and 4. The program also checks two denominator jumps for each branch in five examples and verifies the first twelve binomial coefficients of each of seven example series. These controls do not verify the general proof or give a uniform cutoff.

## Hypergeometric reductions

~~~sh
python3 -B hypergeometric_frobenius.py
~~~

For [M0073](../CONTENTS.md#m0073), the Python standard-library program reconstructs the Frobenius blocks and checks the finite part of Proposition 9.1. It covers each original series separately at primes up to 211 outside its parameter denominator, including the constant reduction of the rank-four series at 2. The 91 cases include 44 pairs of split and nonsplit specializations. The program verifies 160 monic divisor certificates found with PARI/GP, by division and coprimality over the prime field. It also checks 6,342 crossing endpoints, 533,262 digit recursions and 960,838 coefficients from the two-step transitions. These checks do not prove the asymptotic result, supply an exceptional-prime cutoff or test every rational substitution.

## One horizontal solution

The three programs for [M0074](../CONTENTS.md#m0074) use integer and rational arithmetic. Run the following commands from this directory.

```sh
python3 -B horizontal_tensors.py
python3 -B horizontal_lifts.py
python3 -B horizontal_legendre.py
```

- The tensor check compares two recurrences for the Legendre system at 2 through degree 93. It checks endomorphism jets and their scalar controls at the nine primes from 5 to 31. It also compares sparse and full integrality tests on 144 exponential prefixes.
- The lift check compares two logarithmic systems with the same reduction at those nine primes. It evaluates the obstruction at a single value of the new variable, tests numerator valuations at the first six multiples of each prime, and checks the Legendre curvature matrix at 2. There are 324 factorial-series controls.
- The sharpness check compares the marked solution at −1 with the polynomial matrix recurrence. For the seven odd primes up to 19 it checks the first bad coefficient, if present, and the matrix norm bounds through degree $p^2$.

A specialization does not verify the generic lift. The checks establish neither the general integrality criterion nor any assertion about infinitely many primes.

## Inhomogeneous hypergeometric equations

Run `python3 -B inhomogeneous_jets.py` for [M0072](../CONTENTS.md#m0072). The program checks the four residue rows and a choice of unit for every reduced twist modulo one of denominator at most 60. It tests the equality case at a wrapping position and a nearby failing choice.

For the equation with forcing $t(1-t)^q/(1-2t)$, the program computes the zero-initial solution through index 1,600 for $q=0,1/2$. It looks for a denominator divisible by $p^j$ by index $2p^j$ for $7\le p\le101$ prime, $2p^j\le1600$ and the applicable unit condition. The half-power test takes $j=1$ only. A separate control recovers the rational particular solution minus the standard branch. These finite tests establish neither a uniform constant of two nor the general theorems.

## Volume orbits on K3 powers

Run `python3 -B volume_orbits.py` for [M0066](../CONTENTS.md#m0066). The script enumerates the nonzero orbits on binary vectors modulo complementation for the cyclic group on three letters and the symmetric group on six letters. It checks that the least odd orbit size in the six-letter example is 15. Realization by a K3 surface remains open.

## Hypergeometric comparisons and Frobenius jumps

Run these two standard-library programs with assertions enabled.

~~~sh
python3 -B christol_jumps.py
python3 -B tate_jets.py
~~~

For [M0069, Sections 9 and 10](../preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/paper.pdf#page=12), the first program enumerates ordered pairs of disjoint residue multisets in ranks 1–4 and moduli 2–8. It compares 531,876 unit tests across 123,223 lower classes in 51,544 pairs with the Hodge levels. Five coefficient tests include shifted and repeated parameters and a denominator first visible at the fourth digit. Small-prime and nonsplit examples check the limits of the test.

For the rank-four companion it compares every prefix through index 4,096 for all 26 primes at most 101 and through 65,536 for 2 and 11. A separate sieve factors the consecutive ratios through index 100,000 and checks 113,041 increases of prime exponents against Proposition 10.2.

For [M0070](../CONTENTS.md#m0070), the second program checks the Legendre product for dilations 2, 4 and −1 at primes 3, 5, 7, 11, 13 and 17, using powers at most 343. It tests 46 maxima in the noncancelling cases with a separate cancellation control at 3. It also checks 30,618 triangular norm identities, a shear that violates the filtration and a model with alternating increments. The finite checks do not certify the geometric hypotheses, the Hodge comparison or the all-prime statements.

## Semistable limits

Run `python3 -B semistable_jets.py` for [M0069, Section 8.3](../preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/paper.pdf#page=11). The standard-library program generates the Legendre period and its logarithmic companion from the differential equations and compares the coefficients with the binomial and harmonic formulas through degree 257.

For each dilation $c$ in $2,3,-1,4,5$ and each of the 54 odd primes $p$ through 257, the program checks integrality below degree $p$ and the residue of $p[t^p]Q$ in equation (9). It finds the first denominator divisible by $p$ at degree $p$ in 269 cases. The residue vanishes for $p=3$, $c=4$, where the coefficient is still integral. The finite checks do not establish the comparison theorems, M0064’s tensor estimate or the general algebraicity criterion.

## Frobenius and Taylor denominators

~~~sh
python3 -B conjugate_rank.py
python3 -B legendre_jets.py
~~~

For [M0064](../CONTENTS.md#m0064), the first program checks 500 Cartier matrices in genera one through sixteen, the symmetry for 222 unit labels and 1,440 finite-place factorial bounds. For [M0065](../CONTENTS.md#m0065), the second compares two independent expansions through degree 128 and checks the first denominator in the Legendre example for 96 odd primes through degree 520. These finite tests do not certify the geometric arguments, density estimates or conjectural scope.

## Cyclotomic K3 zero-cycles

Run `python3 -B voisin_checks.py` for [M0063](../CONTENTS.md#m0063). The standard-library script checks the age inequalities for 32 slopes in orders 17 and 19, the cyclic group sums for 812 ordered pairs of distinct nontrivial characters and the 6,488 triple cases in orders 3, 5, 7 and 11. Exactly 22 triples survive. It also verifies the two surviving Gaussian triples. The calculations test character bookkeeping, not rational connectedness, motivic transfer or the Chow equalities.

## Lefschetz and permutation criteria

Run `python3 -B square_checks.py` for [M0060](../CONTENTS.md#m0060). The program calculates kernel and cokernel weights by exact elimination on 64 pairs of strings of lengths 1 through 8. It checks 23,750 signed supports using up to four strings of lengths at most five and integral shifts from −2 through 2. For dimensions through eight it checks the scalar inequality and its equality case in 19,792 signed partition comparisons.

Run `python3 -B permutation_checks.py` for [M0061](../CONTENTS.md#m0061). The program compares branching and hook-length dimensions on 1,596 nonempty diagrams through size 18, including 58 rectangles. It checks 432 span bounds and 348 balanced shapes with each hook parameter between zero and four. Both programs use the standard library. These finite calculations do not establish the general identities or geometric hypotheses.

## Schur functors and parity

Run `python3 -B schur_checks.py` for [M0054](../CONTENTS.md#m0054). The standard-library program computes symmetric group characters by the Frobenius coefficient formula. It compares 40 partial trace polynomials with the predicted factorizations for rectangles of size at most 8 and shifts 0 and 2. It checks 704 partition and dimension cases through seven letters, starting with both parity dimensions between 0 and 3. All 486 cases with nonzero image show strict growth in both parities. These finite calculations do not verify the assertions in Chow motives.

## Cubic supports and hypergeometric factors

~~~sh
python3 -B cubic_support.py
python3 -B convolution_walks.py
~~~

For [M0058](../CONTENTS.md#m0058), the first script enumerates 4,944 sets of surviving quadratic monomials in five variables and checks the integer bounds on the remaining rulings. For [M0059](../CONTENTS.md#m0059), the second checks all 71 reduced candidate fractions of denominator at most 15 in the order-four example and verifies a repeated-parameter control. These finite calculations do not establish the geometric or Hodge-theoretic arguments.

## Chow parity projector

Run `python3 -B chow_parity.py` for [M0050](../CONTENTS.md#m0050). The standard-library script enumerates permutations in 54 signed trace cases through seven letters. It checks 540 polynomial cases by exact Euclidean division up to scalars and binomial expansion, including unequal tensor degrees, either parity dimension zero and the extra common roots at multiples of six. In degrees 2 through 6 it computes graded projector ranks by Hodge type, comparing the symmetric powers for an elliptic curve with the projective bundle formula and testing the odd letters used in Corollary 3.

Nine rational linear algebra examples check the projector of Proposition 4 with a nonsemisimple operator and a degenerate pairing on the chosen subspace of model cycle classes. They test the correction after applying the stabilizing power. These calculations do not establish the support arguments, the geometric hypotheses or identities in Chow.

## Hook Schur functors

Run `python3 -B hook_checks.py` for [M0051](../CONTENTS.md#m0051). For the graded space of dimension $1|1$, this standard-library script checks the parity traces and full-cycle characters of all 28 hooks of sizes 1 through 7. It computes 32 positive projector ranks for blocks of sizes and counts $(2,2),(2,3),(2,4),(3,2),(3,3),(4,2)$, testing both block characters. These finite checks do not prove the general representation identities or the assertions about Chow groups.

## Spectral multiplicities and K3 surfaces

Run `python3 -B chow_spectral.py` for [M0049](../CONTENTS.md#m0049). The standard-library script checks 264 evaluations of the partial trace formula for maximum multiplicities 1 through 5 and powers 1 through 3. It enumerates 37 possible coefficient supports for the order-eleven Weierstrass calculation and compares all 1,331 Fourier coefficients in the sixth-power identity. The script checks finite algebraic identities. It does not establish rational equivalence of cycles.

## Hypergeometric diagonals

~~~sh
python3 -B primitive.py
python3 -B morris.py
~~~

For [M0047](../CONTENTS.md#m0047), the first program checks all eight unit orderings in the height-four example, the four failures after deleting a factor and the coefficient identities through degree 100.

For [M0048](../CONTENTS.md#m0048), the second checks the eight prefixes, examples of the denominator calculation and fifteen direct Vandermonde coefficient extractions. The programs use exact arithmetic. The geometry, the external preprint inputs and the arguments for unbounded parameter ranges require mathematical review.

## Lattice Green functions and special values

For [M0044, revision 2](../CONTENTS.md#m0044), run the three programs below as well as the original two example checks in the next section. They use only the standard library. Each prints the SHA-256 hashes of the consolidated source and the program.

~~~sh
python3 -B green_series.py
python3 -B green_degrees.py
python3 -B green_values.py
~~~

- The first checks the Apéry telescoping identity on an interpolation grid of size 8 by 7, the recurrence through index 80, the five-variable example through degree 16 and 1,056 moment identities. It tests Lucas congruences at 5, 7, 11, 13 and 17 through index $6p-1$. For eleven series the 234 columns with total function degree at most two and polynomial coefficient degree at most two have full rank through index 270 modulo 1,000,003. Adding a duplicate leaves rank 234 among 273 columns.
- The second computes the joint field and sum degrees for three triples at the 22 primes from 11 to 101, using the multiplicities of truncation roots. It compares the index with character enumeration at 11, 13, 17 and 19 and tests duplicate and constant inputs.
- The third clears polynomial denominators to verify the four differential substitutions of Lemma 13.1 exactly. It rejects four altered prefactors, checks the coefficient recurrences through degree 30 and the Apéry boundary factor, and distinguishes 152 denominator supports at primes from 5 through 400.

The bounded rank and degree tests do not establish the unbounded independence or growth statements. The polynomial identities leave the analytic, geometric and transcendence arguments to mathematical review. There is no associated Lean proof.

## Rational diagonals and spectral periods

For [M0044](../CONTENTS.md#m0044), [M0045](../CONTENTS.md#m0045) and [M0046](../CONTENTS.md#m0046), run these programs in the checks directory.

~~~sh
python3 -B diagonal_examples.py
python3 -B parity_diagonal.py
python3 -B four_punctures.py
python3 -B heun_periods.py
~~~

The first two programs check the explicit examples in M0044. They compare 82 hypergeometric coefficients and the two trivariate presentations through degree 12, with controls that change the coefficient extraction or numerator. These calculations do not certify the weight argument or the symmetry type.

The [print](../prints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2027-01-01/README.md) prepared from M0044 has its own program, [verify.py](../prints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2027-01-01/verify.py). It checks the explicit examples in that paper for small indices. It does not check the theorem or the Hodge theory.

The third program checks 189 constant terms on nine examples and the rational presentations for powers one through three through degree three. The fourth checks 27,930 finite words, 1,821 curvature matrices, 499 pairs of distinct residue roots and 44 prefixes of length 500. They use exact arithmetic and do not certify the general theorems.

## Frobenius comparisons and canonical coordinates

Run `python3 -B heun_comparison.py` for [M0042](../CONTENTS.md#m0042). The program checks the displaced truncation identities at three through the fourth power of the displacement for all 243 length-five words at two depths and two longer words at two further depths. It also compares the exponentials of the logarithmic quotients through degree 26 for all 81 length-four representatives. An incorrect shift provides a negative control.

Run `python3 -B cartier_comparison.py` for [M0043](../CONTENTS.md#m0043). The script computes both columns of the normalized matrix using rational coefficients. It tests the Legendre changes of cyclic vector at five odd primes and three delay lengths with two choices of divisibility. It also checks the fixed irreducible example at the 19 odd primes through 71. These finite tests do not establish the general results in either paper.

## Apéry-like recurrence

For [M0040](../CONTENTS.md#m0040), run the following commands from this directory.

~~~sh
python3 -B recurrence_roots.py
python3 -B dyadic_checks.py
python3 -B shift_checks.py
python3 -B exp_checks.py
python3 -B height_check.py
~~~

The first script evaluates the polynomial and its derivatives in the prime field for the witnesses in Section 6, including all nonzero residues of B at 37 and 103 in the varying family. It also checks extra primes, perturbations and binary digits. Only the root and simplicity tests used in Section 6 are required for the numerical applications.

The dyadic script compares exact rational coefficients for 4,120 triples, including a box through index 32 and 24 perturbations through index 512. The shift test uses a quadratic unramified extension at three and checks the sharpness example for levels zero through eight. The exponential test uses the 81 words of length four for the indicated split example at three. The height test compares the first failed coefficients for six perturbations in Theorem 5.1.

## Ramified cyclotomic jets

Run `python3 -B ramified_jets.py` for [M0041](../CONTENTS.md#m0041). The program compares the full integral map with the predicted local decompositions in 146 prime comparisons on 100 global matrices. It checks the special pair at two for heights two through five and thicknesses one through 24, and nine other Eisenstein towers. The modular Smith calculation aborts if precision 192 is insufficient. The test at order four and thickness five rejects a separate treatment of the last two branches despite agreement of the determinants. Finite examples do not prove the limiting distributions.

## Optimal Gaussian splittings

Run `python3 -B optimal_splits.py` for [Sharp moment growth in optimal Gaussian row and column splittings](../preprints/sharp-moment-growth-in-optimal-gaussian-row-and-column-splittings-2026-12-29/paper.pdf). The standard-library script tests the Walsh probe for one through five levels and the two-layer version for one through four levels using idealized rates. It also checks a noncommuting two-dimensional trace identity, skew cancellation, the quadratic sign matrices through order 64, and finite identities for the alternating tests and group action. The script does not compute the actual Gaussian rates, optimize the large matrices or verify the limiting arguments.

## Gaussian selection

Run `python3 -B gaussian_kernels.py` for [Gaussian selection and approximation of homogeneous kernels](../preprints/gaussian-selection-and-approximation-of-homogeneous-kernels-2026-12-29/paper.pdf). This standard-library check uses signs of the affine functions on binary three-space for a finite instance of the construction in Section 7. It verifies the symmetries, rank 16, minimum squared row distance $1/2$ and squared Hilbert–Schmidt norm $7/32$ of the block between the indicated invariant subspaces on 128 points. It also checks selected Chebyshev polynomial identities from Section 8. These computations do not establish the asymptotic results.

## Separated translates

Run `python3 -B separated_translates.py` for [Separated translates and the cost of Fourier approximation](../preprints/separated-translates-and-the-cost-of-fourier-approximation-2026-12-29/paper.pdf). The standard-library check compares 1,568 terms in each of two groups of order 256 with their regrouping by signed support in Lemma 2.1. The maximum multiplicities are 5 in the cyclic group and 10 in the binary vector space. These examples test collisions at $d=8$ and $r=3$, outside the lemma’s numerical range. The script separately tests the coefficient bounds at fourteen pairs with $d\ge64r$, and checks scalar inequalities from the cycle arguments. The asymptotic theorems are proved in the paper.

## Confined Collatz trajectories

Run `python3 -B confined_collatz.py` for [A Sub-Square-Root Counting Theorem for Confined Collatz Trajectories](../preprints/a-sub-square-root-counting-theorem-for-confined-collatz-trajectories-2026-12-29/paper.pdf). The standard-library program checks the return gaps, reconstructs the 17 phase intervals of Proposition 7 and counts ordered sextuples of admissible lists with three equal differences modulo a power of three. It also compares the recursion to direct histograms on all 80 contiguous subwords through length eight.

The program compares its results with [confined_collatz.csv](confined_collatz.csv). The first two columns are the rational endpoints in the coordinate $q=2^v$. Read the schedule as text. Each digit equals $2(D-1)+h-1$ for label cap $D$ and outgoing floor increment $h$. The last column is the exact integer moment. The expected outward bounds on the normalized integral, multiplied by $10^{20}$, are 49858189514821473977 and 49858189514821473978. A successful run ends with `PASS`. The separation argument and the passage to the uniform asymptotic count are proved in the manuscript.

## Collatz windows

Run `python3 -B collatz_windows.py` to reproduce the 12 finite samples in [collatz_windows.csv](collatz_windows.csv) for [Predicting Collatz labels from leading digits](../preprints/predicting-collatz-labels-from-leading-digits-2026-12-29/paper.pdf). The script checks the integer deadline and the exact counts, including ties. It uses affine blocks of 13 steps and prefix sums. The table came from a separate direct iteration using a rolling window. The ten bins have left endpoints 0 through 0.9 and width 0.1. Exactly full windows have a separate column. The last sample has 16,777,216 origins and width 4,096. These data illustrate finite behavior and do not prove a limiting inequality.

## Cyclotomic jets

Run `python3 -B jets.py` for [Smith forms and Frobenius lifts for cyclotomic jets](../preprints/smith-forms-and-frobenius-lifts-for-cyclotomic-jets-2026-12-28/paper.pdf). The script compares the formula for the local Smith exponents with direct elimination on 72 cyclotomic reduction matrices counted by prime and thickness. It tests 837 power substitutions by direct polynomial division, including the correction at two. Section 8 is illustrated by 2,052 exact index calculations and 58 comparisons of permutation cycles with cyclotomic residue degrees. These finite checks concern the pairing, Euler factors and canonical substitution. The proof excluding arbitrary lifts below the threshold is in Section 6.

For [Unequal Jets](../preprints/frobenius-lifting-between-unequal-cyclotomic-thickenings-2026-12-29/paper.pdf) run `python3 -B unequal_jets.py` from this directory with the [LaTeX source](../preprints/frobenius-lifting-between-unequal-cyclotomic-thickenings-2026-12-29/build/main.tex) in place. The script reads Table 1, computes the exponent and verifies the lift threshold and obstruction one step below it for all six rows. It also checks the three quadratic tests at two on small targets and reconstructs each cell in Figure 1 by direct elimination. These are finite examples. The general proofs are in the manuscript.

## Square classes in shifted cofactor sums

Run `python3 -B parity.py` for the [square-class manuscript](../preprints/independent-square-classes-in-shifted-sums-of-prime-cofactors-2026-12-28/paper.pdf). It checks 3,003 choices of five linear factors for each of four integers and verifies the exact Cauchy determinant identity. The Fourier examples check subgroup averages, signed relations, and the selection of primes with individual witnesses. The small examples use separate finite parameters. These checks do not establish the asymptotic estimates or the external height hypothesis.

## Products, carries and multiplicative rank

Run `python3 -B giuga.py` with the standard library. It checks the [pair and triple products](../preprints/unique-pair-products-of-primes-and-giuga-numbers-2026-12-28/paper.pdf) for 21 integers and the [reflection and sampling formulas](../preprints/reflection-and-cyclotomic-contact-for-giuga-numbers-2026-12-28/paper.pdf) on six squarefree inputs. For the [rank theorem](../preprints/multiplicative-rank-of-subset-sums-from-the-giuga-congruences-2026-12-28/paper.pdf) it reproduces the six rational bounds in Lemma 2.1 and checks the starting inequalities at 128 prime factors. The general estimates are proved in the manuscript.

## Prime factor bounds

The following programs accompany [Prime factor bounds](../preprints/prime-factor-bounds-for-the-agoh-giuga-conjecture-2026-12-28/paper.pdf).

```sh
python3 -B factor_certificate.py
python3 -B tight/check.py
python3 -B tight/combined.py
c++ -std=c++17 -O3 support/high.cpp -o high
./high
```

The first program checks the lower bound of 8,146 factors. The next two use directed logarithm bounds and continued fractions. The final program checks the 375-prime bound on the Carmichael exponent. The expected summary has 658 nodes, 294 closed leaves, zero open leaves, and maximum 999976552371005 / 1000000000000000. The C++ check may take several minutes.

These calculations are separate from Lean. The computational reports on size and the fifth prime use additional witnesses outside this release.

## Manuscript records

- [M0040 · Frobenius shifts and dyadic rigidity in an Apéry-like recurrence](../preprints/frobenius-shifts-and-dyadic-rigidity-in-an-apery-like-recurrence-2026-12-30/README.md) — dyadic_checks.py, recurrence_roots.py, shift_checks.py, exp_checks.py, height_check.py
- [M0042 · Spectral words and bounded Frobenius matrices for a Heun equation](../preprints/spectral-words-and-bounded-frobenius-matrices-for-a-heun-equation-2026-12-30/README.md) — heun_comparison.py
- [M0043 · Cartier invariance does not determine the canonical coordinate](../preprints/cartier-invariance-does-not-determine-the-canonical-coordinate-2026-12-30/README.md) — cartier_comparison.py
- [M0046 · Recovering spectral periods from Heun reductions](../preprints/recovering-spectral-periods-from-heun-reductions-2026-12-30/README.md) — heun_periods.py
- [M0002 · Smith forms and Frobenius lifts for cyclotomic jets](../preprints/smith-forms-and-frobenius-lifts-for-cyclotomic-jets-2026-12-28/README.md) — jets.py
- [M0003 · Frobenius lifting between unequal cyclotomic thickenings](../preprints/frobenius-lifting-between-unequal-cyclotomic-thickenings-2026-12-29/README.md) — unequal_jets.py
- [M0041 · Smith spectra of ramified jets and the cyclotomic Chinese remainder theorem](../preprints/smith-spectra-of-ramified-jets-and-the-cyclotomic-chinese-remainder-theorem-2026-12-30/README.md) — ramified_jets.py
- [M0010 · Unique pair products of primes and Giuga numbers](../preprints/unique-pair-products-of-primes-and-giuga-numbers-2026-12-28/README.md) — giuga.py
- [M0013 · Independent square classes in shifted sums of prime cofactors](../preprints/independent-square-classes-in-shifted-sums-of-prime-cofactors-2026-12-28/README.md) — parity.py
- [M0014 · Multiplicative rank of subset sums from the Giuga congruences](../preprints/multiplicative-rank-of-subset-sums-from-the-giuga-congruences-2026-12-28/README.md) — giuga.py
- [M0017 · Reflection and cyclotomic contact for Giuga numbers](../preprints/reflection-and-cyclotomic-contact-for-giuga-numbers-2026-12-28/README.md) — giuga.py
- [M0021 · Prime factor bounds for the Agoh–Giuga conjecture](../preprints/prime-factor-bounds-for-the-agoh-giuga-conjecture-2026-12-28/README.md) — factor_certificate.py, tight/check.py, tight/combined.py, support/high.cpp
- [M0029 · Predicting Collatz labels from leading digits](../preprints/predicting-collatz-labels-from-leading-digits-2026-12-29/README.md) — collatz_windows.py, collatz_windows.csv
- [M0030 · A Sub-Square-Root Counting Theorem for Confined Collatz Trajectories](../preprints/a-sub-square-root-counting-theorem-for-confined-collatz-trajectories-2026-12-29/README.md) — confined_collatz.py, confined_collatz.csv
- [M0032 · Separated translates and the cost of Fourier approximation](../preprints/separated-translates-and-the-cost-of-fourier-approximation-2026-12-29/README.md) — separated_translates.py
- [M0033 · Gaussian selection and approximation of homogeneous kernels](../preprints/gaussian-selection-and-approximation-of-homogeneous-kernels-2026-12-29/README.md) — gaussian_kernels.py
- [M0034 · Sharp moment growth in optimal Gaussian row and column splittings](../preprints/sharp-moment-growth-in-optimal-gaussian-row-and-column-splittings-2026-12-29/README.md) — optimal_splits.py
- [M0044 · Logarithms, rational diagonals and algebraic independence of lattice Green functions](../preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md) — diagonal_examples.py, parity_diagonal.py, green_series.py, green_degrees.py, green_values.py
- [M0045 · Minimal rational diagonals for symmetric powers and the four-puncture recurrence](../preprints/minimal-rational-diagonals-for-symmetric-powers-and-the-four-puncture-recurrence-2026-12-30/README.md) — four_punctures.py
- [M0047 · Divisor support and hypergeometric diagonals](../preprints/divisor-support-and-hypergeometric-diagonals-2026-12-30/README.md) — primitive.py
- [M0048 · Hypergeometric diagonals from the Morris identity and an obstruction to factorization in height three](../preprints/hypergeometric-diagonals-from-the-morris-identity-and-an-obstruction-to-factorization-in-height-three-2026-12-30/README.md) — morris.py
- [M0059 · One middle convolution and a binomial factor of a hypergeometric series](../preprints/one-middle-convolution-and-a-binomial-factor-of-a-hypergeometric-series-2026-12-30/README.md) — convolution_walks.py
- [M0076 · Surface realizations of a rank-four hypergeometric series](../preprints/surface-realizations-of-a-rank-four-hypergeometric-series-2026-12-30/README.md) — rank_four_surfaces.py
- [M0077 · Rational diagonals for tensor constructions on abelian schemes](../preprints/rational-diagonals-for-tensor-constructions-on-abelian-schemes-2026-12-30/README.md) — abelian_widths.py, ninths_covers.py
- [M0078 · A rank-four family of rational diagonals of height three](../preprints/a-rank-four-family-of-rational-diagonals-of-height-three-2026-12-31/README.md) — height_three.py
- [M0079 · A surface for the exterior cube of a cyclic triple cover](../preprints/a-surface-for-the-exterior-cube-of-a-cyclic-triple-cover-2026-12-31/README.md) — exterior_cube.py
- [M0080 · Frobenius jumps and diagonals in unitary tensor systems](../preprints/frobenius-jumps-and-diagonals-in-unitary-tensor-systems-2026-12-31/README.md) — unitary_schur.py, unitary_curve_jets.py
- [M0081 · An explicit three-variable rational diagonal for Christol's ninths](../preprints/an-explicit-three-variable-rational-diagonal-for-christols-ninths-2026-12-31/README.md) — christol_ninths.py
- [M0082 · A degree-seven map and an explicit rational diagonal in four variables](../preprints/a-degree-seven-map-and-an-explicit-rational-diagonal-in-four-variables-2026-12-31/README.md) — degree_seven.py
- [M0085 · Moving integer slots in hypergeometric systems and three diagonal certificates](../preprints/moving-integer-slots-in-hypergeometric-systems-and-three-diagonal-certificates-2026-12-31/README.md) — short_certificates.py
- [M0086 · Short coset expansions and hypergeometric diagonals of height three](../preprints/short-coset-expansions-and-hypergeometric-diagonals-of-height-three-2026-12-31/README.md) — coset_identities.py, coset_example.py, coset_example.json
- [M0089 · Rational diagonals and the periods of pointed curves at a split degeneration](../preprints/rational-diagonals-and-the-periods-of-pointed-curves-at-a-split-degeneration-2027-01-01/README.md) — quartic_pencil.py, curve_period_orders.py, nodal_character.py
- [M0094 · Algebraic series as Laurent constant terms](../preprints/algebraic-series-as-laurent-constant-terms-2027-01-01/README.md) — algebraic_ct.py
- [M0049 · Spectral multiplicities and Chow identities for K3 surfaces](../preprints/spectral-multiplicities-and-chow-identities-for-k3-surfaces-2026-12-30/README.md) — chow_spectral.py
- [M0050 · A Chow-action test without a given parity projector](../preprints/a-chow-action-test-without-a-given-parity-projector-2026-12-30/README.md) — chow_parity.py
- [M0051 · Detecting Kimura finiteness with a single hook Schur functor](../preprints/detecting-kimura-finiteness-with-a-single-hook-schur-functor-2026-12-30/README.md) — hook_checks.py
- [M0054 · When a Schur functor detects Kimura finiteness](../preprints/when-a-schur-functor-detects-kimura-finiteness-2026-12-30/README.md) — schur_checks.py
- [M0060 · A generalized inverse on the square and the Lefschetz standard conjecture](../preprints/a-generalized-inverse-on-the-square-and-the-lefschetz-standard-conjecture-2026-12-30/README.md) — square_checks.py
- [M0061 · Permutation projectors and numerical vanishing for Chow motives](../preprints/permutation-projectors-and-numerical-vanishing-for-chow-motives-2026-12-30/README.md) — permutation_checks.py
- [M0063 · Symmetry of zero-cycles on K3 surfaces with cyclotomic action](../preprints/symmetry-of-zero-cycles-on-k3-surfaces-with-cyclotomic-action-2026-12-30/README.md) — voisin_checks.py
- [M0066 · Algebraic tensors and finite image objects on powers of a K3 surface](../preprints/algebraic-tensors-and-finite-image-objects-on-powers-of-a-k3-surface-2026-12-30/README.md) — volume_orbits.py
- [M0058 · The least degree of a support on a very general cubic threefold complement](../preprints/the-least-degree-of-a-support-on-a-very-general-cubic-threefold-complement-2026-12-30/README.md) — cubic_support.py
- [M0064 · A rank bound for the conjugate filtration on abelian varieties](../preprints/a-rank-bound-for-the-conjugate-filtration-on-abelian-varieties-2026-12-30/README.md) — conjugate_rank.py
- [M0065 · Taylor denominators for Gauss–Manin connections with a fibre of abelian type](../preprints/taylor-denominators-for-gauss-manin-connections-with-a-fibre-of-abelian-type-2026-12-30/README.md) — legendre_jets.py
- [M0069 · Integral horizontal germs at a semistable limit of abelian type](../preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/README.md) — semistable_jets.py, christol_jumps.py
- [M0070 · Exact Taylor denominators at a Hodge–Tate limit](../preprints/exact-taylor-denominators-at-a-hodge-tate-limit-2026-12-30/README.md) — tate_jets.py
- [M0072 · Integral solutions of inhomogeneous hypergeometric equations](../preprints/integral-solutions-of-inhomogeneous-hypergeometric-equations-2026-12-30/README.md) — inhomogeneous_jets.py
- [M0073 · Frobenius jumps and Galois groups of two hypergeometric series](../preprints/frobenius-jumps-and-galois-groups-of-two-hypergeometric-series-2026-12-30/README.md) — hypergeometric_frobenius.py
- [M0074 · One horizontal solution and the Lam–Litt integrality conjecture](../preprints/one-horizontal-solution-and-the-lam-litt-integrality-conjecture-2026-12-30/README.md) — horizontal_tensors.py, horizontal_lifts.py, horizontal_legendre.py
- [M0075 · Full linear groups from hypergeometric Frobenius graphs](../preprints/full-linear-groups-from-hypergeometric-frobenius-graphs-2026-12-30/README.md) — hypergeometric_graphs.py
- [M0090 · Computable satisfiability at the Hall bound and universality on one cubic graph](../preprints/computable-satisfiability-at-the-hall-bound-and-universality-on-one-cubic-graph-2027-01-01/README.md) — computable_sat.py, cubic_sat.py
- [M0092 · Splitting and universality below Muchnik degrees of effectively closed sets](../preprints/splitting-and-universality-below-muchnik-degrees-of-effectively-closed-sets-2027-01-01/README.md) — muchnik_streams.py
- [M0093 · Euler factors from sparse Taylor coefficients of differential forms](../preprints/euler-factors-from-sparse-taylor-coefficients-of-differential-forms-2027-01-01/README.md) — sparse_curve.py, sparse_binary.py
