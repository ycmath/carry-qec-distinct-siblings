# Citation verification — Haruna, arXiv:2602.14499v2

Audit date: 2026-08-10
Source read: https://arxiv.org/html/2602.14499v2 (full HTML text, incl. Appendix C)
Scope: equation-level verification of six claimed readings, prior to citing in a mathematics release.
Nothing was modified upstream; this file is the sole artifact.

## Bibliographic facts

| Field | Value as printed in v2 |
|---|---|
| Title | Homological origin of transversal implementability of logical diagonal gates in quantum CSS codes |
| Author | Junichi Haruna |
| Contact | j.haruna1111@gmail.com |
| Affiliation line (verbatim, two lines) | "Graduate School of Informatics, Kyoto University, Japan" / "Center for Quantum Information and Quantum Biology, University of Osaka, Japan" |
| v2 stamp on the HTML | `arXiv:2602.14499v2 [quant-ph] 10 Apr 2026` |
| Submission history | v1: 16 Feb 2026; v2: 10 Apr 2026 |
| Primary category | quant-ph (Quantum Physics) |
| License | arXiv.org perpetual non-exclusive license |
| Funding | MEXT Q-LEAP JPMXS0120319794; JST COI-NEXT JPMJPF2014; JST Moonshot JPMJMS2061; JST CREST JPMJCR24I3 |

Abstract's own wording for the two obstruction maps (short quoted phrases):
- "two Bockstein-type obstruction maps"
- "necessary and sufficient condition"

Note the abstract never names the maps individually; the symbols `β₁^(m)`, `β₂^(m)` first appear in Theorem I.2 (Eq. 2).

## Structural map of the paper (v2)

- II.3 — CSS chain complex `C` over Z₂ (Eqs. 18–21)
- III.1–III.3 — fixed-level classification, Theorem III.1 (Eq. 51)
- III.4 — the matrices `H̃^(m)` (Eqs. 60–61) and `G̃^(m)` (Eq. 70)
- IV.1 — Definition IV.1, lifting problem
- IV.2 — Definition IV.2 (β₁, Eq. 76), Definition IV.3 (β₂, Eq. 81)
- IV.3 — Theorem IV.1 (Eq. 82), Corollary IV.1 (Eq. 92), Proposition IV.1 (Eqs. 98–99), Corollary IV.2 (Eq. 109); level-m complex `C^(m)` (Eqs. 112–118)
- V.1 — fixed-boundary reduction and the Bockstein statement (Eqs. 119–124)
- V.2 — Steane code, Corollary V.1 (Eqs. 125–140)
- V.3 — divisibility and triorthogonality (Eqs. 141–150)
- Appendix C — precise definitions of `T₁^(m)` (Def. C.1, Eq. 183) and `T₂^(m)` (Def. C.2, Eq. 186)

---

## Checklist

### [PARTIAL] 1. Chain complex + transversal diagonal gates as Z-rotations by π/2^(m−1) at level m

Confirmed parts, exactly as printed:

- Eq. 18: `C: C₂ --∂₂--> C₁ --∂₁--> C₀`; Eq. 19: `C₂ ≅ Z₂^{m_Z}, C₁ ≅ Z₂^n, C₀ ≅ Z₂^{m_X}`; Eq. 20: `∂₂ := H_Z^T, ∂₁ := H_X`; Eq. 21: `∂₁∂₂ = 0`, equivalent to the CSS commutativity `H_X H_Z^T = 0 (mod 2)` (Eq. 6).
- Eq. 27: `U(θ/2^{m−1}) := ∏_{j=1}^n exp( iπ (θ_j / 2^{m−1}) (I − Z_j)/2 )`, for `θ ∈ Z_{2^m}^n`.
- Eq. 28 and following text: `U(θ/2^{m−1}) = ∏_j (Z_j^{1/2^{m−1}})^{θ_j}`, and it "belongs to the m-th level of the Clifford hierarchy", citing Gottesman–Chuang. m = 1,2 give Z/S products; m ≥ 3 includes T and √T.

Discrepancy that forces PARTIAL: the paper's gates are **not** uniform. The per-qubit exponent `θ_j` is a free integer mod 2^m; the base angle is π/2^{m−1} but the actual rotation on qubit j is π θ_j / 2^{m−1}. The **uniform** case is the single special case `θ = 1_n`, treated only in §V.3 (Eq. 141 onward), and the paper repeatedly stresses that the framework detects obstructions "even with non-uniform rotation angles" (Corollary V.1). Citing the paper as being about "uniform Z-rotations" inverts its selling point.

### [CONFIRMED] 2. Lifting problem for a class in H₁ with Z/2^m coefficients; source degree 1; m = coefficient depth, not homological degree

- Definition IV.1 (lifting problem): given `θ ∈ V_L^(m) ⊂ Z_{2^m}^n`, find `θ̂ ∈ Z_{2^{m+1}}^n` with (i) `U(θ̂/2^{m−1})` implementing the same logical operator as `U(θ/2^{m−1})`, and (ii) `U(θ̂/2^m)` a valid logical operator.
- Eq. 112: level-m complex `C^(m): C₂^(m) --G̃^(m)--> C₁^(m) --H̃^(m)--> C₀^(m)` over `Z_{2^m}`, with `C₂^(m) = Z_{2^m}^{d_LI^(m)}`, `C₁^(m) = Z_{2^m}^n`, `C₀^(m) = Z_{2^m}^{r_m}` (Eq. 113).
- Eq. 114: `H₁(C^(m); Z_{2^m}) := ker H̃^(m) / im G̃^(m)`; Eq. 115: `H₁(C^(m); Z_{2^m}) = V_LD^(m)`.
- Eq. 117: `[θ] ∈ H₁(C^(m); Z_{2^m})`. Eq. 118: the lifting problem asks whether it admits a lift to `[θ̂] ∈ H₁(C^(m+1); Z_{2^{m+1}})`.
- Eq. 116: for m = 1, `H₁(C^(1); Z₂) = ker H_X / im H_Z^T`, i.e. `C^(1)` is the ordinary CSS complex.

So: source degree is **1** ✅; the coefficient ring is **Z_{2^m}** and m indexes coefficient depth (2-adic depth), **never** a homological degree ✅.

Caveat to carry into any citation: the complex is the **level-dependent** `C^(m)`, not the fixed CSS complex `C`. §V.1 says explicitly that `H̃^(m+1)` "has strictly more rows than `H̃^(m)`" and that "here both the complex and the coefficients change simultaneously". The claimed reading is only correct under the "or a level-dependent variant" clause; drop that clause and it becomes wrong.

Also note the fixed-level classification is stated in **cohomological** form: Theorem III.1 / Eq. 51, `V_LD^(m) ≅ H¹(C; Z₂) ⊗_H S_m`, with `S_m := ⊕_{ν=1}^m 2^{ν−1}(ker H_Z)^{⊗_H(ν−1)}` (Eq. 53). The `H₁(C^(m); Z_{2^m})` description (Eq. 115) is the equivalent matrix-level restatement given in §IV.3.

### [CONFIRMED] 3. Two ordered Bockstein-type obstruction maps, second defined on ker of first; joint vanishing necessary AND sufficient

- Definition IV.2 (First obstruction map), Eq. 76: `β₁^(m): V_LD^(m) → T₁^(m)`, `β₁^(m)([θ]) := [(H̃^(m) ⊙ K) θ] ∈ T₁^(m)`, with `⊙` the row-wise Khatri–Rao product (Eq. 59) and `K` a generator matrix of `ker H_Z` (Eq. 57). Precise target: Def. C.1 / Eq. 183, `T₁^(m) := Z_{2^m}^{(n−m_z)r_m} / im((H̃^(m) ⊙ K) G̃^(m))`.
- Definition IV.3 (Second obstruction map), Eq. 81: **"Define the second obstruction map β₂^(m): ker β₁^(m) → T₂^(m)"**, `β₂^(m)([θ]) := [ (1/2^m) H̃^(m) (θ + G̃^(m) α₀) ] ∈ T₂^(m)`, where α₀ is any solution of Eq. 73. Precise target: Def. C.2 / Eq. 186, `T₂^(m) := Z₂^{r_m} / ( im( H̃^(m)G̃^(m)/2^m )|_{ker((H̃^(m)⊙K)G̃^(m))} + im H̃^(m) )`.
- Ordering is explicit: β₁ is the "compatibility at the current level" map, β₂ the "coefficient extension from Z_{2^m} to Z_{2^{m+1}}" map (text after Eq. 74). β₂ requires β₁([θ]) = 0 as a hypothesis.
- **Theorem IV.1 (Obstructions to existence of lifts)**, Eq. 82: "A lift of θ ∈ V_L^(m) from level m to level m+1 exists if and only if both obstruction maps vanish: `β₁^(m)([θ]) = 0, β₂^(m)([θ]) = 0`." Necessity from construction; sufficiency proved by the explicit lift `θ̂ := θ + G̃^(m)(α₀ + η) + 2^m ω (mod 2^{m+1})` (Eq. 86).
- Well-definedness of both maps: Remarks IV.1, IV.3, proved in Appendix C (Remarks C.2, C.3, C.4).
- Iterated form: Corollary IV.1 (Eq. 92), and Corollary IV.2 "Transversal implementability" (Eq. 109) — a transversal π/2^m rotation of `Z̄(γ)`, γ ∈ ker H_X, exists iff a sequence `{θ^(ν)}_{ν=1}^m` exists with both obstructions vanishing at every ν. Corollary IV.2 relies on Proposition IV.1 (inner-product preservation, Eqs. 98–99) to pin the logical phase.

Terminology check: the paper calls them "Bockstein-type", and §V.1 says outright that `β₂^(m)` "is a Bockstein-type map rather than an exact Bockstein homomorphism" outside the formal fixed-boundary regime.

### [PARTIAL] 4. Fixed-boundary reduction to an ordinary Bockstein of 0 → Z₂ → Z_{2^{m+1}} → Z_{2^m} → 0, of the form β_m([θ]) = [(1/2^m) H_X θ mod 2] in H₀(C; Z₂)

What the paper actually states (§V.1):

- Eq. 119: "we formally fix the boundary operators between levels m and m+1", `H̃^(m+1) → H̃^(m)`, `G̃^(m+1) → G̃^(m)`, with compatibility `H̃^(m)G̃^(m) = 0 (mod 2^{m+1})` (Eq. 120) and the second block formally killed, `H̃^(m) ⊙ K → 0` (Eq. 121).
- Eq. 122: `β₁^(m)([θ]) = [0·θ] = 0` — the first obstruction vanishes identically in this regime.
- **Eq. 123**: `β₂^(m)([θ]) = [ (1/2^m) H̃^(m) θ ] ∈ Z₂^{r_m} / im H̃^(m)`.
- **Eq. 124**: "precisely the Bockstein homomorphism associated with the short exact sequence of coefficient rings" `0 → Z₂ --×2^m--> Z_{2^{m+1}} --mod 2^m--> Z_{2^m} → 0`. Restated as Eq. 153 in the conclusion.

Three deviations from our claimed reading:

1. **The matrix is `H̃^(m)`, not `H_X`.** `H̃^(1) := H_X` (Eq. 60) only; for m ≥ 2, `H̃^(m+1) = [ H̃^(m) ; 2(H̃^(m) ⊙ K) ]` (Eq. 61), so `H̃^(m)` has `r_m` rows built from iterated Hadamard products with `ker H_Z`. Writing `β_m([θ]) = [(1/2^m) H_X θ mod 2]` is correct only at m = 1.
2. **The target group is written `Z₂^{r_m} / im H̃^(m)`, never as `H₀(C; Z₂)`.** The symbol `H₀` does not occur anywhere in v2. `Z₂^{r_m}/im H̃^(m)` is the degree-0 homology / cokernel of the *level-m* complex `C^(m)` reduced mod 2, i.e. `H₀(C^(m); Z₂)` — not `H₀(C; Z₂)` for the plain CSS complex except at m = 1. Calling it `H₀(C;Z₂)` is an interpolation on our side, not the paper's notation.
3. **The regime is "formally fix the boundary operators", not a fixed-boundary theorem.** It is an explicitly formal/heuristic limit stated in prose in §V.1, carrying no theorem or corollary number, and the paper immediately qualifies it: because `H̃^(m+1)` has strictly more rows than `H̃^(m)`, "both the complex and the coefficients change simultaneously", so `β₂^(m)` is "a Bockstein-type map rather than an exact Bockstein homomorphism". A homological-algebra formulation with level-dependent complexes is left as future work (spectral-sequence / double-complex suggestion at the end of §V.1).

Minor: "θ an integer lift" is compatible with the paper — `θ` is a representative in `Z_{2^m}^n`, and the inner products / divisions are computed in Z then reduced (see the convention after Eq. 30) — but the paper does not use the phrase "integer lift".

### [PARTIAL] 5. Recovery of 2^{m+1}-divisibility / triorthogonality criteria as corollaries

§V.3, and only for the uniform-angle specialization `θ = 1_n`:

- Eq. 141: `(H̃^(m) 1_n)_i = Σ_j H̃^(m)_{ij} = wt(H̃^(m)_i)`; logicality of `1_n` ⟺ every row of `H̃^(m)` has weight divisible by `2^m`.
- **Eq. 142**: `(H_X 1_n)_i = wt((H_X)_i) = 0 (mod 2^m)`. Text: "2^m-divisibility of X-stabilizers is necessary for a level-m transversal gate with uniform angles. However, this condition is not sufficient in general."
- Triorthogonality: Eqs. 143–144 define triorthogonal `G`; Eq. 145 `H_X := G_e, H_Z := D`; Eq. 146 the block `4 H_X ⊙ H_X ⊙ H_X` in `H̃^(3)` gives `(H_X ⊙ H_X ⊙ H_X)1_n = 0 (mod 2)`; Eqs. 147–150 expand this into the three parity conditions. Text: "triorthogonality arises as a subset of the logical conditions for θ = 1_n at level m = 3 … and hence are not sufficient for transversal T gates in general."

Deviations:

1. **Index shift.** The paper derives `2^m`-divisibility at level m, not `2^{m+1}`. Concretely a transversal T (angle π/4) is level **m = 3**, giving 8-divisibility = `2^m`. Citing "2^{m+1}-divisibility" is off by one against Haruna's level convention (level m ↔ angle π/2^{m−1}).
2. **Not corollaries.** These are unnumbered §V.3 discussion equations. There is no numbered corollary for divisibility or triorthogonality anywhere in v2; the only lettered results in §V are Corollary V.1 (Steane).
3. **Necessary, not characterizing.** Both the abstract and §V.3 present these as *necessary* conditions arising from the logicality condition at `θ = 1_n`, and the introduction adds that they "do not characterize the vanishing of the obstruction maps". They are recovered from the *logicality* side, not from the *lifting/obstruction* side — a distinction the paper makes deliberately ("logicality and lifting are governed by distinct algebraic structures", §I).

### [CONFIRMED] 6. Worked small-code example exhibiting the obstruction — Steane code

**Section V.2, "Examples of lifting problem: Steane code".** Headline result:

> **Corollary V.1 (Steane code).** For the Steane code, `β₁^(1)` and `β₂^(1)` vanish for the unique logical class, so a level-2 lift exists and a transversal S gate is implementable. However, `β₁^(2)` and `β₂^(2)` do not vanish, so no level-3 lift exists: no transversal T gate is implementable, even with non-uniform rotation angles `θ ∈ Z₈^7`.

Worked detail:
- Eq. 125: `H` = the [7,4,3] Hamming parity-check matrix; `H_X = H_Z = H` (self-dual [[7,1,3]]).
- Eqs. 126–128: `K := [ 1₇^T ; H ]` as a basis of `ker H_Z`.
- Level m = 2: Eq. 129 `H̃^(2) ≃ [ H ; 2H₂ ]` with `H₂ := (h₁∘h₂ ; h₂∘h₃ ; h₃∘h₁)`; Eqs. 130–131 the split logicality conditions; Eq. 132 `β₁^(1)([1₇]) = 0, β₂^(1)([1₇]) = 0`; Eq. 133 `⟨1₇,1₇⟩ = 7 = 3 (mod 4)` so `U(1₇/2)` gives `S† `; Eq. 134 corrected lift `θ̂ = 3·1₇`, Eq. 135 `⟨θ̂,1₇⟩ = 1 (mod 4)`, giving logical S.
- Level m = 3: Eq. 136 `H̃^(3) ≃ [ H ; 2H₂ ; 4H₃ ]`, `H₃ := (h₁∘h₂∘h₃)`; Eqs. 137–138c the three congruences; Eq. 139 general solution `θ^(3) = 2c₀1₇ + 4Σ_i c_i h_i` (`c₀ ∈ Z₄`, `c_i ∈ Z₂`); Eq. 140 `⟨θ^(3),1₇⟩ = 0 ≠ 1 (mod 2)`, so by Proposition IV.1 no lift exists → no transversal T.
- The paper notes the conclusion is consistent with Eastin–Knill and says its framework supplies "a concrete obstruction-theoretic explanation".

Useful anchoring detail if we cite the worked example: in §V.2 the block correspondence is stated per level — at m = 2, the mod-2 condition `H₂θ = 0` corresponds to `β₁^(1)` and the mod-4 condition `Hθ = 0` to `β₂^(1)`; at m = 3, blocks `H` and `2H₂` correspond to `β₂^(2)` while `4H₃` corresponds to `β₁^(2)`.

---

## Verdict summary

| # | Claim | Verdict |
|---|---|---|
| 1 | CSS chain complex; diagonal gates as Z-rotations π/2^(m−1) at Clifford level m | PARTIAL (all confirmed except "uniform") |
| 2 | Lifting of an H₁ class with Z/2^m coefficients; source degree 1; m = coefficient depth | CONFIRMED (complex must be `C^(m)`, level-dependent) |
| 3 | Two ordered Bockstein-type obstructions, β₂ on ker β₁, joint vanishing nec. & suff. | CONFIRMED (Def. IV.2/IV.3, Thm IV.1) |
| 4 | Fixed-boundary reduction to ordinary Bockstein, β_m([θ]) = [(1/2^m)H_X θ mod 2] ∈ H₀(C;Z₂) | PARTIAL (H̃^(m) not H_X; target written as Z₂^{r_m}/im H̃^(m); formal limit, not a theorem) |
| 5 | 2^{m+1}-divisibility / triorthogonality recovered as corollaries | PARTIAL (paper gives 2^m at level m; unnumbered; necessary-only, uniform-angle-only) |
| 6 | Worked small-code example exhibiting the obstruction | CONFIRMED — §V.2, Corollary V.1 |

## Citation-safety note for the release

The formula `β_m: H₁(C; Z/2^m) → H₀(C; Z/2)`, source degree 1, m = coefficient depth, is **defensible in shape but not literal**. Safe form:

> Haruna [arXiv:2602.14499v2] formulates refinement of transversal diagonal gates from level m to m+1 as a lifting problem for a class `[θ] ∈ H₁(C^(m); Z_{2^m})` (Eqs. 114–118) and obtains two obstruction maps `β₁^(m), β₂^(m)` whose joint vanishing is necessary and sufficient (Theorem IV.1, Eq. 82). When the boundary operators are formally held fixed so that only the coefficients extend, `β₁^(m)` vanishes identically and `β₂^(m)([θ]) = [(1/2^m) H̃^(m) θ] ∈ Z₂^{r_m}/im H̃^(m)` is the Bockstein homomorphism of `0 → Z₂ → Z_{2^{m+1}} → Z_{2^m} → 0` (Eqs. 122–124).

Three things must not be asserted: (a) that the complex is the fixed CSS complex `C` (it is `C^(m)`, and `C^(1) = C`); (b) that the map is written with `H_X` (that holds at m = 1 only); (c) that the target is written `H₀(C; Z₂)` — the symbol `H₀` never appears in v2.
