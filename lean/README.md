# Lean proofs

[M0031, Theorem 1](Erasure/README.md) has a separate Lean 4.36.0 project covering both Collatz records. The 42 standalone Lean 4.28.0 files contain 83 statement bindings, including auxiliary lemmas and alternative formulations. The [statement index](STATEMENTS.md) links each proposition to its proof and the theorem that checks the proof against the proposition.

## Reproduction

For M0031 use the [separate build instructions](Erasure/README.md#reproduction). The commands below apply to the standalone files.

Use [elan](https://lean-lang.org/install/) with Lean 4.28.0 and [Mathlib at bb467361](https://github.com/leanprover-community/mathlib4/tree/bb4673611f3fc40318e250422015a5cf122c9ca4). From this directory, run

```sh
lake update
lake exe cache get
sh check.sh Normal.lean
sh check.sh Rows.lean
sh check.sh OrbitCuts.lean
```

Use `sh check.sh` to run all files sequentially. The large factor certificates can take several minutes each. Compile the files separately because they reuse definitions.

## Verification record

For M0090 run `sh check.sh SATThreshold.lean` from this directory after setup. The file compiled in the pinned environment. The path transition reported no axioms and the lower join contradiction reported only `propext` and `Quot.sound`. The two bindings cover finite steps of Section 10. The classification, encoding and reduction theorems remain outside these checks.

The files on Frobenius rows, reflection and heights compiled separately with the pinned versions above. The row proofs also passed a fresh replay against independently written statements. The initial release compiled 27 files. For six large certificates, the released source matched a previously compiled input byte for byte. The release checks also compared the recorded statement and log digests. The reported axioms are drawn from `propext`, `Classical.choice` and `Quot.sound`.

The two dimension inequalities for Collatz edit distance compiled against independently written statements. A second internal check replayed the bindings. The combined file here compiled again after changes to line wrapping. Both declarations reported only the three axioms above. The arithmetic estimates and the cited Subspace Theorem remain outside these bindings.

For M0038 the three standalone sources contain separately written statements followed by proofs and their checked bindings. All three compiled and passed a fresh replay in the pinned environment. Each printed axiom list contains only propositional extensionality, classical choice and quotient soundness.

For M0035 the abstract minimization was compiled and replayed against a separately written statement. The specialization to real linear maps uses finite-dimensional rank–nullity. The combined standalone source was compiled again with the same Lean and Mathlib versions. The entropy inequalities, the alternatives and the geometric applications remain hypotheses or written arguments.

The scope of each standalone check is the proposition in `AgohLock`. A definition alone proves nothing. For example, the orbit criterion requires an orbit with the stated properties. Its existence for every candidate composite remains unresolved.

| File and subject | Checked bindings | Release check |
|---|---|---|
| [SATThreshold.lean](SATThreshold.lean) · M0090 | [`Path`](SATThreshold.lean#L6), [`Clash`](SATThreshold.lean#L11) | Compiled |
| [Splitting.lean](Splitting.lean) · M0038 | [`ExactArithmeticSplit`](Splitting.lean#L23) | Compiled and replayed |
| [TransCarry.lean](TransCarry.lean) · M0038 | [`TranscendentalCarry`](TransCarry.lean#L16) | Compiled and replayed |
| [Shift.lean](Shift.lean) · M0038 | [`StationaryShift`](Shift.lean#L40) | Compiled and replayed |
| [InformationLoss.lean](InformationLoss.lean) · Lattice optimization and specialization in M0035 | [`InformationLossMinimum`](InformationLoss.lean#L12) | Compiled and replayed |
| [Erasure.lean](Erasure/Erasure.lean) · Both records in Theorem 1 of M0031 | [CollatzStatement.AllWidths](Erasure/ErasureProof.lean#L83) | Compiled in Lean 4.36.0 |
| [OrbitCuts.lean](OrbitCuts.lean) · Dimension inequalities in Section 2 of the Collatz edit-distance paper | [`DimensionRecovery`](OrbitCuts.lean#L15), [`WeightedInequality`](OrbitCuts.lean#L34) | Compiled and replayed |
| [Rows.lean](Rows.lean) · Divisibility of the number of exponents moved by multiplication by a prime, as in [Jets, Proposition 7.2](../preprints/smith-forms-and-frobenius-lifts-for-cyclotomic-jets-2026-12-28/paper.pdf#page=9) | [`RowContact`](Rows.lean#L12), [`RowWeak`](Rows.lean#L16) | Compiled and replayed |
| [Reflection.lean](Reflection.lean) · Sampled detection of failed cofactor congruences and existence of inverses | [`GridDetect`](Reflection.lean#L29), [`GridInverse`](Reflection.lean#L38) | Compiled |
| [PairHeights.lean](PairHeights.lean) · Heights at two specified arguments and their predecessors | [`PairHeights`](PairHeights.lean#L20) | Compiled |
| [Normal.lean](Normal.lean) · Short products and the exceptional reciprocal sum | [`NormalCount`](Normal.lean#L25), [`NormalTail`](Normal.lean#L59), [`NormalMass`](Normal.lean#L69) | Compiled |
| [Contact.lean](Contact.lean) · Cyclotomic divisibility, the two classical congruences and the open implication | [`ContactRows`](Contact.lean#L136), [`ContactOne`](Contact.lean#L140), [`ContactTwoSum`](Contact.lean#L144), [`ContactTwoAgoh`](Contact.lean#L147), [`ContactThree`](Contact.lean#L150), [`ExtensionCriteria`](Contact.lean#L157) | Compiled |
| [Rounded.lean](Rounded.lean) · The quadratic representation criterion, coordinates and positivity | [`RoundedRows`](Rounded.lean#L144), [`RoundedAxes`](Rounded.lean#L149), [`RoundedGiuga`](Rounded.lean#L153), [`RoundedAgoh`](Rounded.lean#L157), [`RoundedPositive`](Rounded.lean#L161) | Compiled |
| [Count8146.lean](Count8146.lean) · At least 8,146 prime factors in a composite solution | [`Final8146`](Count8146.lean#L36), [`Agoh8146`](Count8146.lean#L67) | Prior compilation, hash matched |
| [Largest.lean](Largest.lean) · At least 8,154 factors if none exceeds 10^4800 | [`Final8154`](Largest.lean#L42), [`Agoh8154`](Largest.lean#L76) | Prior compilation, hash matched |
| [Second.lean](Second.lean) · At least 8,154 factors if at most one exceeds 10^2200 | [`FinalSecond`](Second.lean#L56), [`AgohSecond`](Second.lean#L62) | Prior compilation, hash matched |
| [Third.lean](Third.lean) · At least 8,154 factors if at most two exceed 10^750 | [`FinalThird`](Third.lean#L44), [`AgohThird`](Third.lean#L50) | Prior compilation, hash matched |
| [Fourth.lean](Fourth.lean) · At least 8,154 factors if at most three exceed 10^220 | [`FinalFourth`](Fourth.lean#L45), [`AgohFourth`](Fourth.lean#L51) | Prior compilation, hash matched |
| [Height.lean](Height.lean) · A size restriction when there are fewer than 8,154 factors | [`FinalHeight`](Height.lean#L43), [`AgohHeight`](Height.lean#L50) | Prior compilation, hash matched |
| [Pairs.lean](Pairs.lean) · Pair bounds from two cofactor conditions | [`EndpointBound`](Pairs.lean#L29), [`GiugaPair`](Pairs.lean#L36), [`AgohPair`](Pairs.lean#L43) | Compiled |
| [Transitive.lean](Transitive.lean) · Rigidity under equality of column multisets | [`TransitiveRigidity`](Transitive.lean#L35), [`TransitiveRank`](Transitive.lean#L43) | Compiled |
| [Orbit.lean](Orbit.lean) · Orthogonality, dimension and the small-orbit criterion | [`OrbitOrthogonal`](Orbit.lean#L29), [`OrbitDimension`](Orbit.lean#L34), [`SmallOrbitIffPrime`](Orbit.lean#L40) | Compiled |
| [Moments.lean](Moments.lean) · Integer consequences under the MomentData assumptions | [`MomentBalance`](Moments.lean#L27), [`MomentRigid`](Moments.lean#L32) | Compiled |
| [Shell.lean](Shell.lean) · Representation of one and two in the specified integral form | [`ShellUnit`](Shell.lean#L41), [`ShellAxes`](Shell.lean#L47), [`ShellTwo`](Shell.lean#L54) | Compiled |
| [Trace.lean](Trace.lean) · Matrix trace obstruction under explicit row and column assumptions | [`TraceGap`](Trace.lean#L23), [`TraceNoPeriod`](Trace.lean#L30), [`LinearTracePeriod`](Trace.lean#L37) | Compiled |
| [Gluing.lean](Gluing.lean) · Kernel and defect of the gluing map | [`GluingKernel`](Gluing.lean#L32), [`GluingDefect`](Gluing.lean#L36) | Compiled |
| [Completions.lean](Completions.lean) · Separation of candidate two-prime products | [`ProductGap`](Completions.lean#L26), [`TwoPossibleProducts`](Completions.lean#L20) | Compiled |
| [Charge.lean](Charge.lean) · Exact valuation and avoidance statements for deletion charges | [`CarryAvoid`](Charge.lean#L15), [`CarryOutside`](Charge.lean#L26), [`CarryCharge`](Charge.lean#L39) | Compiled |
| [Outside.lean](Outside.lean) · Lower bounds for primes outside the selected support | [`OutsidePower`](Outside.lean#L40), [`Outside8146`](Outside.lean#L46) | Compiled |
| [ChargeTransfer.lean](ChargeTransfer.lean) · Transferring divisibility in the square-class test | [`ChargeTransfer`](ChargeTransfer.lean#L7) | Compiled |
| [LocalSquares.lean](LocalSquares.lean) · A local quadratic-residue test under specified Pell conditions | [`LocalSquares`](LocalSquares.lean#L14) | Compiled |
| [PeriodCut.lean](PeriodCut.lean) · Estimates for a common multiple of the specified periods | [`PeriodCut`](PeriodCut.lean#L33), [`PeriodRate`](PeriodCut.lean#L40) | Compiled |
| [Compression.lean](Compression.lean) · Compression of simultaneous integer images | [`Compression`](Compression.lean#L46) | Compiled |
| [Separation.lean](Separation.lean) · An auxiliary separation inequality | [`SeparationBound`](Separation.lean#L10) | Compiled |
| [Grid.lean](Grid.lean) · Divisor grid and weighted version | [`Grid`](Grid.lean#L38), [`GridWeighted`](Grid.lean#L52) | Compiled |
| [SupportCauchy.lean](SupportCauchy.lean) · Cauchy estimates on the full support | [`SupportCauchyFactorial`](SupportCauchy.lean#L37), [`SupportCauchyPower`](SupportCauchy.lean#L43), [`SupportCauchyCompressed`](SupportCauchy.lean#L70) | Compiled |
| [JointCauchy.lean](JointCauchy.lean) · Cauchy comparison for the joint data | [`JointCauchy`](JointCauchy.lean#L19) | Compiled |
| [Cauchy.lean](Cauchy.lean) · Cauchy products and nonsingularity | [`CauchyProduct`](Cauchy.lean#L16), [`CauchyNonsingular`](Cauchy.lean#L23) | Compiled |
| [WeightedSigns.lean](WeightedSigns.lean) · Weighted sign bound | [`WeightedSigns`](WeightedSigns.lean#L16) | Compiled |
| [SignBound.lean](SignBound.lean) · Sign bound | [`SignBound`](SignBound.lean#L13) | Compiled |
| [Winding.lean](Winding.lean) · Odd winding obstruction | [`OddWindingGap`](Winding.lean#L7) | Compiled |
| [Dual.lean](Dual.lean) · Binary dual detection | [`DualDetection`](Dual.lean#L6) | Compiled |
| [GapSum.lean](GapSum.lean) · Correlation sum identity | [`GapSum`](GapSum.lean#L6) | Compiled |

## Manuscript records

- [M0002 · Smith forms and Frobenius lifts for cyclotomic jets](../preprints/smith-forms-and-frobenius-lifts-for-cyclotomic-jets-2026-12-28/README.md) — Rows
- [M0006 · Rigidity of unit vectors in integral lattices of residue classes](../preprints/rigidity-of-unit-vectors-in-integral-lattices-of-residue-classes-2026-12-28/README.md) — Transitive, Moments
- [M0008 · Short product collisions in normal sets of primes](../preprints/short-product-collisions-in-normal-sets-of-primes-2026-12-28/README.md) — Normal
- [M0016 · Cyclotomic contact and a quadratic form for the Agoh–Giuga congruences](../preprints/cyclotomic-contact-and-a-quadratic-form-for-the-agoh-giuga-congruences-2026-12-28/README.md) — Contact, Rounded
- [M0017 · Reflection and cyclotomic contact for Giuga numbers](../preprints/reflection-and-cyclotomic-contact-for-giuga-numbers-2026-12-28/README.md) — Reflection, PairHeights
- [M0021 · Prime factor bounds for the Agoh–Giuga conjecture](../preprints/prime-factor-bounds-for-the-agoh-giuga-conjecture-2026-12-28/README.md) — Count8146, Largest, Second, Third, Fourth, Height, Pairs
- [M0026 · Size and prime divisors of an Agoh–Giuga counterexample](../preprints/size-and-prime-divisors-of-an-agoh-giuga-counterexample-2026-12-28/README.md) — Count8146, Largest, Second, Third, Fourth, Height, Pairs
- [M0027 · Five large primes in the first remaining case of Agoh–Giuga](../preprints/five-large-primes-in-the-first-remaining-case-of-agoh-giuga-2026-12-28/README.md) — Count8146, Largest, Second, Third, Fourth, Height
- [M0028 · Edit distance between Collatz trajectories](../preprints/edit-distance-between-collatz-trajectories-2026-12-29/README.md) — OrbitCuts
- [M0031 · Erasing a block of a bounded Collatz trajectory](../preprints/erasing-a-block-of-a-bounded-collatz-trajectory-2026-12-29/README.md) — Erasure
- [M0035 · An Arithmetic Formula for Information Loss under Smooth Maps](../preprints/an-arithmetic-formula-for-information-loss-under-smooth-maps-2026-12-29/README.md) — InformationLoss
- [M0038 · Exact projection entropy at incommensurable scales](../preprints/exact-projection-entropy-at-incommensurable-scales-2026-12-30/README.md) — Splitting, TransCarry, Shift
- [M0090 · Computable satisfiability at the Hall bound and universality on one cubic graph](../preprints/computable-satisfiability-at-the-hall-bound-and-universality-on-one-cubic-graph-2027-01-01/README.md) — SATThreshold
