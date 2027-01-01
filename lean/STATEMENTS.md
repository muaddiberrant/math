# Formal statement index

For the standalone files, each row links the proposition in `AgohLock`, the proof used to establish it and the final theorem followed by its `#print axioms` command. See the [verification record](README.md#verification-record) for the status of each file.

## SATThreshold

[M0090](../CONTENTS.md#m0090) · Section 10. A bit path beginning at zero and ending at one contains a rise. Two sequences forced to zero through the designated position contradict the first clause joining them at that position.

| Statement | Proof | Binding |
|---|---|---|
| [`Path`](SATThreshold.lean#L6) | [`Threshold.path`](SATThreshold.lean#L48) | [`locked_Path`](SATThreshold.lean#L96) |
| [`Clash`](SATThreshold.lean#L11) | [`Threshold.clash`](SATThreshold.lean#L80) | [`locked_Clash`](SATThreshold.lean#L99) |

## Splitting

[M0038](../preprints/exact-projection-entropy-at-incommensurable-scales-2026-12-30/paper.pdf) · An algebraic prefix and suffix count over number fields, with polynomial growth in the suffix length bound. The identification with scheduled labels in M0035 is in prose.

| Statement | Proof | Binding |
|---|---|---|
| [`ExactArithmeticSplit`](Splitting.lean#L23) | [`ArithmeticSplitting.exactSplit`](Splitting.lean#L442) | [`locked_ExactArithmeticSplit`](Splitting.lean#L518) |

## TransCarry

[M0038](../preprints/exact-projection-entropy-at-incommensurable-scales-2026-12-30/paper.pdf) · Finitely many possible prefix differences for a transcendental real base and digits given by rational polynomials. Reduction of arbitrary real vector digits to these digits is in prose.

| Statement | Proof | Binding |
|---|---|---|
| [`TranscendentalCarry`](TransCarry.lean#L16) | [`TransCarry.finiteCarry`](TransCarry.lean#L177) | [`locked_TranscendentalCarry`](TransCarry.lean#L210) |

## Shift

[M0038](../preprints/exact-projection-entropy-at-incommensurable-scales-2026-12-30/paper.pdf) · An explicit lower bound in natural logarithms for a conditional grid entropy under a stationary approximate translation. The proof starts with a finite transition kernel. The construction of that kernel and the application to projection entropy are in prose.

| Statement | Proof | Binding |
|---|---|---|
| [`StationaryShift`](Shift.lean#L40) | [`ClockShift.stationaryShift`](Shift.lean#L637) | [`locked_StationaryShift`](Shift.lean#L677) |

## InformationLoss

[M0035, Proposition 10 and (17)](../preprints/an-arithmetic-formula-for-information-loss-under-smooth-maps-2026-12-29/paper.pdf#page=11) gives a minimum over arithmetic subspaces. The bound on structure costs, the entropy inequalities and the three alternatives of Proposition 8 are hypotheses. The [specialization to real linear maps](InformationLoss.lean#L214) also checks rank–nullity for the restricted map. The formal proof does not establish the analytical hypotheses or any dimension theorem.

| Statement | Proof | Binding |
|---|---|---|
| [`InformationLossMinimum`](InformationLoss.lean#L12) | [`ArithmeticInformation.minimum`](InformationLoss.lean#L138) | [`locked_InformationLossMinimum`](InformationLoss.lean#L242) |

## Erasure

[M0031, Theorem 1](../preprints/erasing-a-block-of-a-bounded-collatz-trajectory-2026-12-29/paper.pdf#page=1) has a separate [Lean 4.36.0 project](Erasure/README.md). The [statement CollatzStatement.AllWidths](Erasure/ErasureProof.lean#L51-L93) covers every fixed width, arbitrary laws and both records. The [final theorem collatz_erasure](Erasure/Erasure.lean#L11-L17) uses the [integer specialization](Erasure/ErasureProof.lean#L3757) of a compiled number-field Subspace Theorem. The [axiom reports and build record](Erasure/README.md#verification-record) cover this theorem. The paper's additional counting and recovery results are outside the formalization.

## OrbitCuts

[Section 2 of the Collatz edit-distance paper](../preprints/edit-distance-between-collatz-trajectories-2026-12-29/paper.pdf#page=2) uses these two rank inequalities. The application to actual trajectories is a separate argument.

| Statement | Proof | Binding |
|---|---|---|
| [`DimensionRecovery`](OrbitCuts.lean#L15) | [`OrbitCuts.recover`](OrbitCuts.lean#L117) | [`locked_DimensionRecovery`](OrbitCuts.lean#L212) |
| [`WeightedInequality`](OrbitCuts.lean#L34) | [`OrbitCuts.bound`](OrbitCuts.lean#L162) | [`locked_WeightedInequality`](OrbitCuts.lean#L217) |

## Rows

[Proposition 7.2 of Jets](../preprints/smith-forms-and-frobenius-lifts-for-cyclotomic-jets-2026-12-28/paper.pdf#page=9) tests each prime divisor of the same integer using the exponents modulo that integer minus one. These bindings cover the finite permutation criterion. The unequal-thickness discrepancy bounds have separate mathematical proofs.

| Statement | Proof | Binding |
|---|---|---|
| [`RowContact`](Rows.lean#L12) | [`CyclotomicRows.rowContact`](Rows.lean#L70) | [`locked_RowContact`](Rows.lean#L103) |
| [`RowWeak`](Rows.lean#L16) | [`CyclotomicRows.rowWeak`](Rows.lean#L93) | [`locked_RowWeak`](Rows.lean#L106) |

## Reflection

| Statement | Proof | Binding |
|---|---|---|
| [`GridDetect`](Reflection.lean#L29) | [`Reflection.GridDetect`](Reflection.lean#L168) | [`locked_GridDetect`](Reflection.lean#L199) |
| [`GridInverse`](Reflection.lean#L38) | [`Reflection.GridInverse`](Reflection.lean#L93) | [`locked_GridInverse`](Reflection.lean#L202) |

## PairHeights

| Statement | Proof | Binding |
|---|---|---|
| [`PairHeights`](PairHeights.lean#L20) | [`Reflection.PairHeights`](PairHeights.lean#L128) | [`locked_PairHeights`](PairHeights.lean#L204) |

## Normal

| Statement | Proof | Binding |
|---|---|---|
| [`NormalCount`](Normal.lean#L25) | [`NormalProducts.count`](Normal.lean#L127) | [`locked_NormalCount`](Normal.lean#L577) |
| [`NormalTail`](Normal.lean#L59) | [`NormalProducts.tail`](Normal.lean#L265) | [`locked_NormalTail`](Normal.lean#L580) |
| [`NormalMass`](Normal.lean#L69) | [`NormalProducts.mass`](Normal.lean#L455) | [`locked_NormalMass`](Normal.lean#L583) |

## Contact

| Statement | Proof | Binding |
|---|---|---|
| [`ContactRows`](Contact.lean#L136) | [`AgContact.rows`](Contact.lean#L1037) | [`locked_ContactRows`](Contact.lean#L1108) |
| [`ContactOne`](Contact.lean#L140) | [`AgContact.one`](Contact.lean#L1051) | [`locked_ContactOne`](Contact.lean#L1111) |
| [`ContactTwoSum`](Contact.lean#L144) | [`AgContact.twoSum`](Contact.lean#L1064) | [`locked_ContactTwoSum`](Contact.lean#L1114) |
| [`ContactTwoAgoh`](Contact.lean#L147) | [`AgContact.twoAgoh`](Contact.lean#L1080) | [`locked_ContactTwoAgoh`](Contact.lean#L1117) |
| [`ContactThree`](Contact.lean#L150) | [`AgContact.three`](Contact.lean#L1084) | [`locked_ContactThree`](Contact.lean#L1120) |
| [`ExtensionCriteria`](Contact.lean#L157) | [`AgContact.criteria`](Contact.lean#L1095) | [`locked_ExtensionCriteria`](Contact.lean#L1123) |

## Rounded

| Statement | Proof | Binding |
|---|---|---|
| [`RoundedRows`](Rounded.lean#L144) | [`AgRound.witnessRows`](Rounded.lean#L1254) | [`locked_RoundedRows`](Rounded.lean#L1290) |
| [`RoundedAxes`](Rounded.lean#L149) | [`AgRound.witnessAxes`](Rounded.lean#L1259) | [`locked_RoundedAxes`](Rounded.lean#L1293) |
| [`RoundedGiuga`](Rounded.lean#L153) | [`AgRound.giuga`](Rounded.lean#L1270) | [`locked_RoundedGiuga`](Rounded.lean#L1296) |
| [`RoundedAgoh`](Rounded.lean#L157) | [`AgRound.agoh`](Rounded.lean#L1283) | [`locked_RoundedAgoh`](Rounded.lean#L1299) |
| [`RoundedPositive`](Rounded.lean#L161) | [`AgRound.witnessPositive`](Rounded.lean#L1265) | [`locked_RoundedPositive`](Rounded.lean#L1302) |

## Count8146

| Statement | Proof | Binding |
|---|---|---|
| [`Final8146`](Count8146.lean#L36) | [`AgohBound.giuga8146`](Count8146.lean#L4457) | [`locked_Final8146`](Count8146.lean#L4471) |
| [`Agoh8146`](Count8146.lean#L67) | [`AgohBound.agoh8146`](Count8146.lean#L4463) | [`locked_Agoh8146`](Count8146.lean#L4474) |

## Largest

| Statement | Proof | Binding |
|---|---|---|
| [`Final8154`](Largest.lean#L42) | [`AgohCap.giuga8154`](Largest.lean#L4726) | [`locked_Final8154`](Largest.lean#L4773) |
| [`Agoh8154`](Largest.lean#L76) | [`AgohCap.agoh8154`](Largest.lean#L4764) | [`locked_Agoh8154`](Largest.lean#L4776) |

## Second

| Statement | Proof | Binding |
|---|---|---|
| [`FinalSecond`](Second.lean#L56) | [`AgohSecondBound.giugaSecond`](Second.lean#L5198) | [`locked_FinalSecond`](Second.lean#L5258) |
| [`AgohSecond`](Second.lean#L62) | [`AgohSecondBound.agohSecond`](Second.lean#L5249) | [`locked_AgohSecond`](Second.lean#L5261) |

## Third

| Statement | Proof | Binding |
|---|---|---|
| [`FinalThird`](Third.lean#L44) | [`AgohThirdBound.giugaThird`](Third.lean#L5478) | [`locked_FinalThird`](Third.lean#L5531) |
| [`AgohThird`](Third.lean#L50) | [`AgohThirdBound.agohThird`](Third.lean#L5522) | [`locked_AgohThird`](Third.lean#L5534) |

## Fourth

| Statement | Proof | Binding |
|---|---|---|
| [`FinalFourth`](Fourth.lean#L45) | [`AgohFourthBound.giugaFourth`](Fourth.lean#L5553) | [`locked_FinalFourth`](Fourth.lean#L5587) |
| [`AgohFourth`](Fourth.lean#L51) | [`AgohFourthBound.agohFourth`](Fourth.lean#L5578) | [`locked_AgohFourth`](Fourth.lean#L5590) |

## Height

| Statement | Proof | Binding |
|---|---|---|
| [`FinalHeight`](Height.lean#L43) | [`AgohHeightBound.giugaHeight`](Height.lean#L5645) | [`locked_FinalHeight`](Height.lean#L5679) |
| [`AgohHeight`](Height.lean#L50) | [`AgohHeightBound.agohHeight`](Height.lean#L5670) | [`locked_AgohHeight`](Height.lean#L5682) |

## Pairs

| Statement | Proof | Binding |
|---|---|---|
| [`EndpointBound`](Pairs.lean#L29) | [`AgohPairCost.endpoint`](Pairs.lean#L1066) | [`locked_EndpointBound`](Pairs.lean#L1202) |
| [`GiugaPair`](Pairs.lean#L36) | [`AgohPairCost.giugaPair`](Pairs.lean#L1163) | [`locked_GiugaPair`](Pairs.lean#L1205) |
| [`AgohPair`](Pairs.lean#L43) | [`AgohPairCost.agohPair`](Pairs.lean#L1193) | [`locked_AgohPair`](Pairs.lean#L1208) |

## Transitive

| Statement | Proof | Binding |
|---|---|---|
| [`TransitiveRigidity`](Transitive.lean#L35) | [`AgTransitive.rigidity`](Transitive.lean#L159) | [`locked_TransitiveRigidity`](Transitive.lean#L228) |
| [`TransitiveRank`](Transitive.lean#L43) | [`AgTransitive.dimension`](Transitive.lean#L217) | [`locked_TransitiveRank`](Transitive.lean#L231) |

## Orbit

| Statement | Proof | Binding |
|---|---|---|
| [`OrbitOrthogonal`](Orbit.lean#L29) | [`AgOrbit.orthogonal`](Orbit.lean#L196) | [`locked_OrbitOrthogonal`](Orbit.lean#L393) |
| [`OrbitDimension`](Orbit.lean#L34) | [`AgOrbit.dimension`](Orbit.lean#L290) | [`locked_OrbitDimension`](Orbit.lean#L396) |
| [`SmallOrbitIffPrime`](Orbit.lean#L40) | [`AgOrbit.criterion`](Orbit.lean#L383) | [`locked_SmallOrbitIffPrime`](Orbit.lean#L399) |

## Moments

| Statement | Proof | Binding |
|---|---|---|
| [`MomentBalance`](Moments.lean#L27) | [`AgMoment.balance`](Moments.lean#L206) | [`locked_MomentBalance`](Moments.lean#L219) |
| [`MomentRigid`](Moments.lean#L32) | [`AgMoment.rigid`](Moments.lean#L212) | [`locked_MomentRigid`](Moments.lean#L222) |

## Shell

| Statement | Proof | Binding |
|---|---|---|
| [`ShellUnit`](Shell.lean#L41) | [`AgShell.shellUnit`](Shell.lean#L565) | [`locked_ShellUnit`](Shell.lean#L645) |
| [`ShellAxes`](Shell.lean#L47) | [`AgShell.shellAxes`](Shell.lean#L592) | [`locked_ShellAxes`](Shell.lean#L648) |
| [`ShellTwo`](Shell.lean#L54) | [`AgShell.shellTwo`](Shell.lean#L598) | [`locked_ShellTwo`](Shell.lean#L651) |

## Trace

| Statement | Proof | Binding |
|---|---|---|
| [`TraceGap`](Trace.lean#L23) | [`AgTrace.traceGap`](Trace.lean#L249) | [`locked_TraceGap`](Trace.lean#L282) |
| [`TraceNoPeriod`](Trace.lean#L30) | [`AgTrace.noPeriod`](Trace.lean#L270) | [`locked_TraceNoPeriod`](Trace.lean#L285) |
| [`LinearTracePeriod`](Trace.lean#L37) | [`AgTrace.linearPeriod`](Trace.lean#L158) | [`locked_LinearTracePeriod`](Trace.lean#L288) |

## Gluing

| Statement | Proof | Binding |
|---|---|---|
| [`GluingKernel`](Gluing.lean#L32) | [`AgGlue.kernel`](Gluing.lean#L136) | [`locked_GluingKernel`](Gluing.lean#L255) |
| [`GluingDefect`](Gluing.lean#L36) | [`AgGlue.defect`](Gluing.lean#L230) | [`locked_GluingDefect`](Gluing.lean#L258) |

## Completions

| Statement | Proof | Binding |
|---|---|---|
| [`ProductGap`](Completions.lean#L26) | [`PairClosure.productGap`](Completions.lean#L468) | [`locked_ProductGap`](Completions.lean#L484) |
| [`TwoPossibleProducts`](Completions.lean#L20) | [`PairClosure.twoProducts`](Completions.lean#L475) | [`locked_TwoPossibleProducts`](Completions.lean#L487) |

## Charge

| Statement | Proof | Binding |
|---|---|---|
| [`CarryAvoid`](Charge.lean#L15) | [`AgCarry.avoid`](Charge.lean#L296) | [`locked_CarryAvoid`](Charge.lean#L460) |
| [`CarryOutside`](Charge.lean#L26) | [`AgCarry.outside`](Charge.lean#L366) | [`locked_CarryOutside`](Charge.lean#L463) |
| [`CarryCharge`](Charge.lean#L39) | [`AgCarry.charge`](Charge.lean#L405) | [`locked_CarryCharge`](Charge.lean#L466) |

## Outside

| Statement | Proof | Binding |
|---|---|---|
| [`OutsidePower`](Outside.lean#L40) | [`AgOutside.outsidePower`](Outside.lean#L1477) | [`locked_OutsidePower`](Outside.lean#L1499) |
| [`Outside8146`](Outside.lean#L46) | [`AgOutside.outside8146`](Outside.lean#L1491) | [`locked_Outside8146`](Outside.lean#L1502) |

## ChargeTransfer

| Statement | Proof | Binding |
|---|---|---|
| [`ChargeTransfer`](ChargeTransfer.lean#L7) | [`chargeTransfer`](ChargeTransfer.lean#L29) | [`locked_ChargeTransfer`](ChargeTransfer.lean#L52) |

## LocalSquares

| Statement | Proof | Binding |
|---|---|---|
| [`LocalSquares`](LocalSquares.lean#L14) | [`PellObstruction.localSquares`](LocalSquares.lean#L261) | [`locked_LocalSquares`](LocalSquares.lean#L280) |

## PeriodCut

| Statement | Proof | Binding |
|---|---|---|
| [`PeriodCut`](PeriodCut.lean#L33) | [`AgPeriod.cut`](PeriodCut.lean#L594) | [`locked_PeriodCut`](PeriodCut.lean#L627) |
| [`PeriodRate`](PeriodCut.lean#L40) | [`AgPeriod.rate`](PeriodCut.lean#L611) | [`locked_PeriodRate`](PeriodCut.lean#L630) |

## Compression

| Statement | Proof | Binding |
|---|---|---|
| [`Compression`](Compression.lean#L46) | [`AgGrid.compression`](Compression.lean#L907) | [`locked_Compression`](Compression.lean#L948) |

## Separation

| Statement | Proof | Binding |
|---|---|---|
| [`SeparationBound`](Separation.lean#L10) | [`AgohQuant.separation`](Separation.lean#L192) | [`locked_SeparationBound`](Separation.lean#L205) |

## Grid

| Statement | Proof | Binding |
|---|---|---|
| [`Grid`](Grid.lean#L38) | [`AgGrid.grid`](Grid.lean#L488) | [`locked_Grid`](Grid.lean#L595) |
| [`GridWeighted`](Grid.lean#L52) | [`AgGrid.gridWeighted`](Grid.lean#L571) | [`locked_GridWeighted`](Grid.lean#L598) |

## SupportCauchy

| Statement | Proof | Binding |
|---|---|---|
| [`SupportCauchyFactorial`](SupportCauchy.lean#L37) | [`AgSupport.factorialEstimate`](SupportCauchy.lean#L1315) | [`locked_SupportCauchyFactorial`](SupportCauchy.lean#L1426) |
| [`SupportCauchyPower`](SupportCauchy.lean#L43) | [`AgSupport.powerEstimate`](SupportCauchy.lean#L1355) | [`locked_SupportCauchyPower`](SupportCauchy.lean#L1429) |
| [`SupportCauchyCompressed`](SupportCauchy.lean#L70) | [`AgSupport.compressedEstimate`](SupportCauchy.lean#L1418) | [`locked_SupportCauchyCompressed`](SupportCauchy.lean#L1432) |

## JointCauchy

| Statement | Proof | Binding |
|---|---|---|
| [`JointCauchy`](JointCauchy.lean#L19) | [`AgJoint.jointCauchy`](JointCauchy.lean#L230) | [`locked_JointCauchy`](JointCauchy.lean#L263) |

## Cauchy

| Statement | Proof | Binding |
|---|---|---|
| [`CauchyProduct`](Cauchy.lean#L16) | [`AgohCauchy.product`](Cauchy.lean#L107) | [`locked_CauchyProduct`](Cauchy.lean#L136) |
| [`CauchyNonsingular`](Cauchy.lean#L23) | [`AgohCauchy.nonsingular`](Cauchy.lean#L120) | [`locked_CauchyNonsingular`](Cauchy.lean#L139) |

## WeightedSigns

| Statement | Proof | Binding |
|---|---|---|
| [`WeightedSigns`](WeightedSigns.lean#L16) | [`AgohJointSigns.weightedSigns`](WeightedSigns.lean#L202) | [`locked_WeightedSigns`](WeightedSigns.lean#L272) |

## SignBound

| Statement | Proof | Binding |
|---|---|---|
| [`SignBound`](SignBound.lean#L13) | [`AgohJointSigns.signBound`](SignBound.lean#L105) | [`locked_SignBound`](SignBound.lean#L160) |

## Winding

| Statement | Proof | Binding |
|---|---|---|
| [`OddWindingGap`](Winding.lean#L7) | [`winding`](Winding.lean#L48) | [`locked_OddWindingGap`](Winding.lean#L80) |

## Dual

| Statement | Proof | Binding |
|---|---|---|
| [`DualDetection`](Dual.lean#L6) | [`dualDetection`](Dual.lean#L44) | [`locked_DualDetection`](Dual.lean#L75) |

## GapSum

| Statement | Proof | Binding |
|---|---|---|
| [`GapSum`](GapSum.lean#L6) | [`gapSum`](GapSum.lean#L30) | [`locked_GapSum`](GapSum.lean#L42) |
