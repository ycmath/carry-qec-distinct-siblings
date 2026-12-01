# The Dual-Rail Carry and the Bockstein Obstructions of CSS Codes Are Distinct Siblings: a Scoped No-Go

**Won Chul Yang** (independent researcher) — wcy0969@gmail.com

**Public edition v1.0 (2026).**

---

## Abstract

Two obstruction theories look alike. On the carrier side, the dual-rail four-valued carrier D4 has a degree-one, 2-primary cohomological obstruction — the *carry*, the resolved-face character χ ∈ H¹(V₄;𝔽₂) = 𝔽₂², realized as the socle differential of the resolved block [10]. On the quantum side, Haruna's homological framework for transversal diagonal gates in CSS codes [1] organizes the refinement of gate levels as a lifting problem for a degree-one homology class with ℤ/2^m coefficients, obstructed by two Bockstein-type maps; the level m is a 2-adic *coefficient depth*, not a homological degree. Both theories are degree-one and 2-primary: genuine *siblings*. This paper proves they are **distinct** siblings, in a precisely scoped sense. On the carrier side we compute both candidate coefficient towers completely. The **native** tower H¹(V₄; ℤ/2^m) collapses: since V₄ has exponent 2 and ℤ₂ is torsion-free, every generator image lies in {0, 2^{m−1}} and reduces to zero mod 2 for every m ≥ 2, so the tower has no rungs above the first — yet the first Bockstein β(χ) = χ² = x² + y² ≠ 0 is a genuine obstruction with no tower to live in. The **twisted** tower H¹(V₄; ℤ/2^m_χ) (sign local system) has all rungs — it is C₂ ⊕ C₂ at every level, with a persistent class e_m — but the connecting obstruction of the persistent class vanishes identically, δ_m(e_m) = 0, while a two-term chain complex of CSS shape exhibits a nonzero coefficient Bockstein on the quantum side (and Haruna's Steane-code example gives a nonzero obstruction pair on a genuine code). The two candidates are mutually exclusive on exactly the property an identification would need: obstruction without tower, or tower without obstruction. We package this as a **no-go theorem**: under six explicitly stated admissibility axioms (extension of the substrate identification, phase retention, full V₄-awareness, CSS valuation, exact-sequence naturality, obstruction compatibility), no functor identifies the carrier carry with the CSS-side Bockstein obstruction — the vanishing δ_m(e_m) = 0 against a nonzero Bockstein value violates naturality, and the native alternative has no tower at all. The no-go is a statement about the stated axiom class, not about arbitrary unconstrained assignments; we discuss exactly what would have to be given up. Finally, we prove a **no-single-isomorphism** theorem for the carrier's negation-cost levels: H¹(V₄;𝔽₂) has exactly four classes, so no single degree-one class can injectively encode the level filtration, and in any coefficient tower a reduction-persistent class has zero connecting obstruction by exactness — the correct object is a level-indexed family, with the level as irreducible data. All finite identities and the all-m ladder arguments are machine-verified in Lean 4 (core only) and independently replayed.

---

## 1. Introduction

The dual-rail carrier D4 — the four-element De Morgan lattice {UNK, FAL, TRU, CON} of Belnap's four-valued logic [12], with the Klein four-group V₄ of dual-rail symmetries — carries exactly one essential cohomological obstruction, in degree one: the *carry*, the resolved-face character in H¹(V₄;𝔽₂) = 𝔽₂², realized intrinsically as the nonsplit socle extension of the resolved block [10]. The published companion releases of this series pin its complexity shadow (the exact negation-cost law ν = dec on the resolved face [8], and dec as a character-tower length [9]) and its degree rigidity (no genuine degree-three De Morgan cohomology [11]).

On the quantum side, Haruna [1] gave a homological account of transversal diagonal gates in CSS codes: a CSS code determines a chain complex; a transversal Z-rotation at Clifford level m acts through classes with ℤ/2^m coefficients; refining level m to m + 1 is a lifting problem, obstructed by an ordered pair of Bockstein-type maps whose joint vanishing is necessary and sufficient. Two structural facts matter here: the obstructed class lives in homological **degree one**, and the level m enters as a 2-adic **coefficient depth** — not as a homological degree.

So the two theories are *siblings*: both degree-one, both 2-primary, both organized by towers of ℤ/2^m coefficients. The resemblance invites identification: is the carrier carry the m = 1 rung of a CSS-side Bockstein tower, with the carrier's negation-cost level matching the Clifford level? **This paper proves the answer is no, in a precisely scoped sense, and pins exactly why.**

**Main results.**

1. **(The native ladder stops; §4.)** H¹(V₄; ℤ/2^m) = Hom(V₄, ℤ/2^m) has every generator image in {0, 2^{m−1}}; for every m ≥ 2 these reduce to 0 mod 2, so the reduction to H¹(V₄;𝔽₂) has zero image and the inverse limit vanishes. Yet the first Bockstein is nonzero: β(χ) = χ² = x² + y² ≠ 0 in H²(V₄;𝔽₂), identified completely by restriction to the three cyclic subgroups. *An obstruction with no tower.*
2. **(The twisted tower absorbs; §5.)** For the sign local system ℤ/2^m_χ, we compute H¹(V₄; ℤ/2^m_χ) ≅ C₂ ⊕ C₂ for every m, with explicit basis {e_m, d_m}, reduction maps e_{m+1} ↦ e_m, d_{m+1} ↦ 0 (so the inverse limit is C₂, generated by the persistent system), and connecting maps δ_m(e_m) = 0, δ_m(d_m) = xy. *A tower whose persistent class has zero obstruction* — the tower exists by absorbing the carry into the coefficient action.
3. **(The dilemma and the witness; §6.)** The two carrier candidates are mutually exclusive on exactly the property an identification would need. On the CSS side, a two-term chain complex of CSS shape (stated with its limitations) has nonzero coefficient Bockstein at every level; Haruna's own Steane-code computation [1, §V.2] provides a genuine-code witness.
4. **(The no-go; §7.)** Under Axioms A–F, stated in full, no functor identifies the carrier carry with the CSS-side Bockstein obstruction. The proof is short because the preparation is complete: exact-sequence naturality would force δ_m(e_m) ↦ nonzero Bockstein values, but δ_m(e_m) = 0; and the native candidate has no tower to map. We state carefully what the theorem does *not* say.
5. **(No single isomorphism for the levels; §8.)** H¹(V₄;𝔽₂) has exactly four elements; no single degree-one class injectively encodes the negation-cost levels m = 1, 2, 3, …; and in any coefficient tower, exactness (im ρ = ker δ) forces every reduction-persistent class to have zero connecting obstruction. The correct encoding is a level-indexed family; the level index is irreducible data.

**Verification.** The finite identities and — notably — the *all-m* ladder statements are machine-verified in Lean 4 (core only, no `sorry`, no `native_decide`; the all-m statements by symbolic integer arithmetic, not enumeration), and independently replayed by standalone scripts (§10).

**Provenance of the external anchor.** The claims we attribute to [1] were verified against the arXiv v2 full text (definitions, theorem numbers, and the Steane example are cited by their v2 numbering); where our simplified witness differs from Haruna's general machinery (level-dependent complexes; the "fixed-boundary" reduction is a formal limit in [1], not a theorem), we say so explicitly (§6.2, §7.3).

---

## 2. The carrier side

### 2.1 The carrier and its symmetry group

**Definition 2.1.** The carrier D4 is L = (𝔽₂)² in dual-rail coordinates: UNK = (0,0), TRU = (1,0), FAL = (0,1), CON = (1,1), ordered componentwise. Its symmetry group is the Klein four-group V₄ = ⟨σ, P⟩, where σ(u) = u + (1,1) is the De Morgan involution (swaps UNK ↔ CON and TRU ↔ FAL) and P(u₊,u₋) = (u₋,u₊) is the monotone rail swap (swaps TRU ↔ FAL, fixes UNK, CON). The **resolved face** is R = {TRU, FAL}. The **carry** is the resolved-face character

> χ ∈ Hom(V₄, 𝔽₂) = H¹(V₄;𝔽₂),   χ(P) = χ(σ) = 1, χ(σP) = 0

— the character detecting nontrivial action on R; its kernel is {1, σP}.

We write H\*(V₄;𝔽₂) = 𝔽₂[x, y] (polynomial on two degree-one generators dual to P and σ; [6, Ch. II–III]); in this notation χ = x + y, and H¹ = ⟨x, y⟩, H² = ⟨x², xy, y²⟩.

The carry is not just a character: it is the extension class of the nonsplit socle sequence of the resolved block over 𝔽₂[V₄], realized by an intrinsic graded differential — this is proved in the companion release [10] and not repeated here. The negation-cost filtration dec(f) of [8, 9] gives the carry its complexity shadow; the *level* m of that filtration is the parameter whose cohomological encoding §8 settles.

### 2.2 Two conventions

Throughout, "cocycle/coboundary" computations on V₄ use inhomogeneous cochains with the bar differential; for a V₄-module A, Z¹(V₄;A) is the group of crossed homomorphisms f(gh) = f(g) + g·f(h) with f(1) = 0, and B¹ = {g ↦ g·c − c} [5, Ch. IV].

---

## 3. The quantum side, and the sibling premise

A CSS code [2, 3] determines a chain complex over ℤ (X- and Z-stabilizers as boundary maps). Haruna [1] shows: transversal diagonal gates at Clifford level m [4] (Z-rotations by π/2^{m−1}, with per-qubit exponents) act through homology with ℤ/2^m coefficients of a level-dependent complex; the logical action at fixed level admits a cohomological classification [1, Thm. III.1]; and refining m → m + 1 is a **lifting problem** for a class in H₁ of the level-m complex with ℤ/2^m coefficients [1, Def. IV.1, Eqs. 117–118], obstructed by an ordered pair of Bockstein-type maps β₁ [1, Def. IV.2] and β₂ (defined on ker β₁) [1, Def. IV.3], whose joint vanishing is necessary and sufficient [1, Thm. IV.1]; multi-level implementability is governed by iterating the pair [1, Cor. IV.2]. In a reduced ("fixed-boundary") regime, [1, §V.1] relates the obstruction to the ordinary connecting map of the coefficient sequence

> 0 → ℤ/2 → ℤ/2^{m+1} → ℤ/2^m → 0,

with the explicit caveat that in general both the complex and the coefficients change with the level, so the genuine object is "a Bockstein-type map rather than an exact Bockstein homomorphism" [1, §V.1].

**The sibling premise.** Two structural readings follow. (i) The obstructed class has homological **degree one** — the lifting problem lives on H₁. (ii) The Clifford level m is a **coefficient depth** — the tower is 2-adic in the coefficients, not an ascent in homological degree. The carrier carry (§2) is likewise degree-one and 2-primary. So the two theories are siblings, and the identification question is genuine — it cannot be dismissed by a degree mismatch. The remainder of the paper shows the siblings are *distinct*.

---

## 4. The native ladder stops at m = 1

**Theorem 4.1 (order-2 classification).** In ℤ/2^m (m ≥ 1), the elements a with 2a = 0 are exactly {0, 2^{m−1}}. Consequently Hom(V₄, ℤ/2^m) = {homomorphisms with both generator images in {0, 2^{m−1}}} ≅ (ℤ/2)², for every m.

*Proof.* Write the modulus as 2p with p = 2^{m−1}. If 0 ≤ a < 2p and 2a ≡ 0 (mod 2p), then 2a ∈ {0, 2p} since 0 ≤ 2a < 4p; so a ∈ {0, p}. A homomorphism from V₄ is determined by its generator images, each of order dividing 2. ∎

**Theorem 4.2 (the ladder stops).** For every m ≥ 2, the mod-2 reduction H¹(V₄; ℤ/2^m) → H¹(V₄; 𝔽₂) has zero image, and lim← H¹(V₄; ℤ/2^m) = 0.

*Proof.* By Theorem 4.1, every generator image is 0 or 2^{m−1}; for m ≥ 2, 2^{m−1} is even, so both reduce to 0 mod 2: the reduction of every homomorphism is the zero character. For the limit: the reduction ℤ/2^{m+1} → ℤ/2^m sends the order-2 elements {0, 2^m} to {0} (2^m ≡ 0 mod 2^m), so any compatible system of homomorphisms is zero from level 2 downward, hence zero. ∎

So there is no native tower above the first rung. But the first rung genuinely obstructs:

**Theorem 4.3 (the first Bockstein is nonzero).** Let β : H¹(V₄;𝔽₂) → H²(V₄;𝔽₂) be the Bockstein of 0 → ℤ/2 → ℤ/4 → ℤ/2 → 0. Then

> β(χ) = χ² = x² + y² ≠ 0.

*Proof.* Represent χ by the integer lift χ̃ with values in {0,1}. The standard cocycle formula gives β(χ)(g,h) = (χ̃(g) + χ̃(h) − χ̃(gh))/2 mod 2, which is 1 exactly when χ(g) = χ(h) = 1 — i.e. on the four pairs (g,h) ∈ {P, σ}². To identify the class, restrict to the three cyclic subgroups. On ⟨P⟩: χ restricts to the nonzero character, and the Bockstein of the nonzero character of C₂ is the generator of H²(C₂;𝔽₂) (the classifying obstruction of ℤ/4 → ℤ/2), i.e. x²|⟨P⟩ ≠ 0. Writing β(χ) = a x² + b xy + c y², restriction to ⟨P⟩ (where y ↦ 0) gives a = 1; restriction to ⟨σ⟩ (where x ↦ 0) gives c = 1; restriction to the diagonal ⟨σP⟩ (where both x and y restrict to the generator t) gives (a + b + c) t², and since χ(σP) = 0 the restricted character is zero, so its Bockstein is zero: a + b + c = 0, hence b = 0. Thus β(χ) = x² + y² = (x+y)² = χ² (squares are additive in characteristic 2), and it is nonzero since a = 1. ∎

**Summary of §4.** The native candidate has a genuine degree-one, 2-primary obstruction — and *no tower for it to live in*. As a candidate for a CSS-side dictionary it fails on the tower axis.

---

## 5. The twisted tower has all rungs — and absorbs the obstruction

Let A_m = ℤ/2^m_χ denote ℤ/2^m with the sign action g·a = (−1)^{χ(g)} a.

**Theorem 5.1 (the twisted H¹, all m).** For every m ≥ 1:

1. Z¹(V₄; A_m) = {(a,b) ∈ A_m² : 2(a−b) = 0}, where (a,b) = (f(P), f(σ)) and then f(σP) = a − b is forced; so |Z¹| = 2^{m+1}.
2. B¹(V₄; A_m) = {(t,t) : t ∈ 2A_m}; so |B¹| = 2^{m−1} (and 1 for m = 1).
3. H¹(V₄; A_m) ≅ C₂ ⊕ C₂, with basis e_m = [(1,1)] and d_m = [(2^{m−1}, 0)] (for m = 1: d₁ = [(1,0)]).

*Proof.* A normalized crossed homomorphism is determined by a = f(P), b = f(σ): the relation σP = Pσ gives f(σP) = a + P·b = a − b and also b + σ·a = b − a, so 2(a − b) = 0; the relations P² = σ² = 1 give f(1) = a + P·a = a − a = 0, automatically satisfied — so the single condition is 2(a−b) = 0. Counting: b is free (2^m choices), and a ∈ b + {x : 2x = 0} = b + {0, 2^{m−1}} (2 choices), giving |Z¹| = 2^{m+1}. Coboundaries: (δc)(P) = P·c − c = −2c and likewise for σ, so B¹ = {(−2c, −2c)} = {(t,t) : t ∈ 2A_m}, of size 2^{m−1} (Theorem 4.1's count of doubles). The quotient has order 2^{m+1}/2^{m−1} = 4; every class squares to zero: 2·(a,b) = (2a, 2b) with 2a = 2b (from the cocycle condition) lies in B¹ exactly when 2a ∈ 2A_m — always. So H¹ ≅ C₂ ⊕ C₂. The displayed pairs are non-coboundary representatives with distinct classes: (1,1) ∉ B¹ since 1 ∉ 2A_m for m ≥ 1; (2^{m−1},0) has unequal coordinates while all coboundaries have equal ones; their difference (1 − 2^{m−1}, 1) likewise. ∎

**Theorem 5.2 (reductions and the limit).** The coefficient reduction A_{m+1} → A_m induces e_{m+1} ↦ e_m and d_{m+1} ↦ 0; hence lim← H¹(V₄; A_m) ≅ C₂, generated by the persistent system (e_m)_m.

*Proof.* Reduction sends (1,1) ↦ (1,1) — the same representative — and (2^m, 0) ↦ (2^m mod 2^m, 0) = (0,0). The inverse limit of C₂ ⊕ C₂'s along maps killing the second factor is C₂. ∎

**Theorem 5.3 (connecting maps).** For the sequence 0 → 𝔽₂ → A_{m+1} → A_m → 0 (the kernel is 2^m·A_{m+1} ≅ 𝔽₂ with **trivial** V₄-action, since −1 ≡ 1 mod 2), the connecting map δ_m : H¹(V₄; A_m) → H²(V₄; 𝔽₂) satisfies

> δ_m(e_m) = 0   and   δ_m(d_m) = xy ≠ 0.

*Proof.* δ_m(e_m) = 0: the cocycle (a,b) = (1,1) over A_m lifts to the cocycle (1,1) over A_{m+1} — the defining condition 2(a−b) = 0 holds identically — so the connecting obstruction of e_m vanishes (a cocycle lift exists). δ_m(d_m): lift the representative (2^{m−1}, 0) of d_m to the cochain f̃ with f̃(P) = 2^{m−1}, f̃(σ) = 0, f̃(σP) = 2^{m−1}, f̃(1) = 0 in A_{m+1}, and measure its cocycle defect (δf̃)(g,h) = f̃(g) + g·f̃(h) − f̃(gh) ∈ 2^m A_{m+1} ≅ 𝔽₂. A direct evaluation over the sixteen pairs gives the 2-cocycle which is nonzero exactly on the four pairs (g, h) with g ∈ {σ, σP}, h ∈ {P, σP}. Identify its class by restrictions as in Theorem 4.3: on ⟨P⟩ the defect vanishes ((P,P) is not among the four pairs), so a = 0; on ⟨σ⟩ likewise ((σ,σ) is not among them), so c = 0; on the diagonal ⟨σP⟩ the pair (σP, σP) *is* among them, so the restriction is the nonzero class t² = (a+b+c)t², giving b = 1. Hence the class is xy. In particular δ_m(d_m) ≠ 0. ∎

**Summary of §5.** The twisted candidate has all the rungs — at the price of absorbing the carry into the coefficient action — and its *persistent* class e_m has **zero** connecting obstruction at every level. As a candidate for a CSS-side dictionary it fails on the obstruction axis.

**Corollary 5.4 (the dilemma).** The native candidate has a nonzero obstruction and no tower (§4); the twisted candidate has a full tower and zero persistent obstruction (§5). No carrier-side coefficient tower among these candidates carries both a persistent class and a nonzero connecting obstruction — the exact combination a Bockstein dictionary would need.

*Proof.* Immediate from Theorems 4.2 and 4.3 (native: obstruction, no tower) together with Theorems 5.2 and 5.3 (twisted: tower, zero persistent obstruction). ∎

---

## 6. The CSS side has both: witnesses

### 6.1 A two-term witness complex

**Proposition 6.1.** Let C be the two-term chain complex ℤ³ →^{∂} ℤ³ with

> ∂ = H_X = [[1,1,0], [1,0,1], [0,1,1]]

(the even-parity triangle). For every m ≥ 1, the vector θ_m = 2^{m−1}·(1,1,1) is a cycle mod 2^m, and the connecting map (ordinary Bockstein) of 0 → ℤ/2 → ℤ/2^{m+1} → ℤ/2^m → 0 in the homology of C sends

> β_m([θ_m]) = [(1/2^m)·∂θ_m mod 2] = [(1,1,1)] ≠ 0 in H₀(C; 𝔽₂),

since (1,1,1) has odd parity while the mod-2 column span of H_X is the even-parity plane.

*Proof.* ∂θ_m = 2^{m−1}·(2,2,2) = 2^m·(1,1,1) ≡ 0 mod 2^m, so θ_m is a cycle; the Bockstein of a homology class with integer-lifted cycle θ is [∂θ / 2^m mod 2] by the standard snake computation, giving (1,1,1). Nonvanishing: any 𝔽₂-combination x·(1,1,0) + y·(1,0,1) + z·(0,1,1) = (x+y, x+z, y+z) has coordinate sum 2(x+y+z) ≡ 0, even parity; (1,1,1) has odd parity. ∎

**Scope of the witness (stated plainly).** C is a *presentation-level* complex of CSS shape: it is the X-check matrix of a 3-bit even-parity relation with one redundant check, there are no Z-stabilizers, and it is not a distance-optimized code. Its role is purely existential — the CSS-side formalism supports towers in which a persistent-type class has *nonzero* connecting obstruction at every level. For a genuine code witness we point to Haruna's own computation on the Steane [[7,1,3]] code [1, §V.2, Cor. V.1]: the level-1 obstruction pair vanishes (transversal S exists) while the level-2 pair does not (no transversal T, even allowing non-uniform angles).

### 6.2 What the genuine CSS object is

On the quantum side the exact obstruction is the ordered pair (β₁, β₂) on level-dependent complexes [1, Defs. IV.2–IV.3, Thm. IV.1]; the single ordinary Bockstein of Proposition 6.1 corresponds to the reduced fixed-boundary regime, which [1, §V.1] itself presents as a formal limit ("a Bockstein-type map rather than an exact Bockstein homomorphism"). This only *sharpens* the separation of §7: the carrier side cannot even match the reduced single-Bockstein shadow, let alone the genuine two-map object.

---

## 7. The no-go theorem

### 7.1 The admissibility axioms

We call a functorial assignment F from carrier-side data to CSS-side data a **bridge** if it satisfies:

- **Axiom A (substrate extension).** On the phase-quotiented meet-only substrate, F restricts to the identity-type substrate correspondence (it extends, rather than replaces, the underlying combinatorial identification of resolved-face data with code data).
- **Axiom B (phase retention).** The target retains enough phase information to distinguish phase-sensitive lifts; F does not factor through the quotient that forgets all phases.
- **Axiom C (full symmetry awareness).** The source carries the full action of V₄ = ⟨P, σ⟩, not merely a resolved-face fragment.
- **Axiom D (CSS valuation).** The target assigns to the carrier data a chain complex of CSS shape and a homology class in the appropriate ℤ/2^m-coefficient group, for every level m.
- **Axiom E (exact-sequence naturality).** Coefficient short exact sequences on the carrier side map to coefficient short exact sequences on the CSS side, and F commutes with the connecting homomorphisms.
- **Axiom F (obstruction compatibility).** F carries the carrier's tower obstruction data to the CSS-side obstruction (the Bockstein in the reduced regime; the obstruction pair when level-dependent structure is retained), compatibly with the level.

Axioms A–D say the bridge is about the right objects; Axioms E–F say it is about the right *maps*. Without E, "the carry maps to the Bockstein" has no mathematical content; without F, the conclusion would not concern obstructions at all. We regard A–F as the minimal content of the informal phrase "the carry is the bottom rung of the CSS Bockstein tower".

### 7.2 The theorem

**Theorem 7.1 (no-go).** No bridge F (Axioms A–F) identifies the carrier carry, with either of its coefficient towers (§4, §5), with the CSS-side Bockstein obstruction of a complex carrying a nonzero obstruction (e.g. §6.1, or the Steane computation of [1]). Precisely:

1. **Native option.** If F assigns the carry the native tower H¹(V₄;ℤ/2^m), then by Theorem 4.2 there is no nonzero system above m = 1 to map: Axiom F has empty content at every level m ≥ 2, and the level structure required by Axiom D cannot be realized.
2. **Twisted option.** If F assigns the carry the twisted tower with its persistent class e_m (the only reduction-compatible nonzero choice, by Theorem 5.2), then Axiom E forces F(δ_m(e_m)) = β_m(F(e_m)); the left side is F(0) = 0 (Theorem 5.3), while the right side is a nonzero Bockstein value whenever the target complex has one (§6). Contradiction.

*Proof.* Contained in the statement: (1) is Theorem 4.2; (2) is Theorem 5.3 against Proposition 6.1 (or any target with nonzero obstruction), using E and F exactly once each. ∎

### 7.3 What the theorem does and does not say

- **It is axiom-scoped.** Theorem 7.1 rules out every bridge satisfying A–F. It does not rule out arbitrary unconstrained assignments; in particular the *vacuous* assignment (send the carry to a liftable class with zero obstruction) exists and satisfies A–E — it fails only F's requirement that obstruction data be carried to obstruction data nontrivially. Any escape from the no-go must give up one of the six axioms, and each axiom names exactly what would be lost.
- **The genuine CSS object makes it harder, not easier.** The full quantum obstruction is the ordered pair (β₁, β₂) on level-dependent complexes (§6.2); a bridge would have to match *that*, and the carrier side cannot even match its single-Bockstein shadow.
- **Both sides keep their own structure.** Nothing here diminishes either theory: the carrier's carry is a genuine degree-one obstruction with an intrinsic module realization [10]; the CSS tower is a genuine obstruction theory [1]. They are siblings — with distinct parents.
- **V₄-scoped.** All carrier computations are for the four-element carrier's symmetry group; extensions to larger De Morgan lattices are not claimed.

---

## 8. No single isomorphism for the level filtration

The negation-cost filtration dec(f) of [8, 9] assigns to each resolved-face function a level m ≥ 0. Could a single degree-one cohomology class encode the levels?

**Theorem 8.1 (counting).** H¹(V₄;𝔽₂) = Hom(V₄,𝔽₂) has exactly four elements. Hence there is no injective assignment of the levels {0, 1, 2, 3, 4} (or any five levels) to single degree-one classes; and any assignment sending every positive level to one fixed class (e.g. the dec-detecting character) collapses the level data.

*Proof.* A homomorphism is determined by its two generator values (classification as in [10, 11]); 2² = 4. Five pairwise-distinct values cannot exist among four classes (pigeonhole; machine-checked). ∎

**Theorem 8.2 (tower obstruction).** Let (K_m)_m be any tower of V₄-coefficient modules with short exact sequences 0 → K₁ → K_{m+1} → K_m → 0 and connecting maps δ_m. If a class ξ_m ∈ H¹(V₄;K_m) is *reduction-persistent* (in the image of H¹(V₄;K_{m+1}) → H¹(V₄;K_m)), then δ_m(ξ_m) = 0. Hence no tower admits a class that is simultaneously reduction-persistent and has nonzero connecting obstruction — level-by-level obstruction *values* and a single persistent *class* are mutually exclusive carriers of the level data.

*Proof.* The long exact sequence gives im(reduction) = ker(δ_m). ∎

**Remark 8.3 (the correct encoding).** Theorems 8.1–8.2 do not make the level data inaccessible; they show the level index is *irreducible*. The correct object is the level-indexed family m ↦ (H¹(V₄; K_m), δ_m) — for instance the twisted tower of §5, or the signed-unipotent family K_m = (ℤ/2^m)² with P acting by [[1,1],[0,−1]] and σ trivially, whose levelwise H¹ is C₂ with nonzero connecting map at every level (replayed for m = 1…6; §10). One keeps, for each m, a levelwise obstruction value; one does not compress the family into a single class. The level is data, not decoration — exactly parallel to the level/degree distinction on the quantum side (§3).

---

## 9. Scope, and what is not claimed

- **Axiom-scoped no-go.** §7.3. No claim is made about assignments violating A–F, and no claim of the form "no relation of any kind exists".
- **Substrate correspondences are not treated.** Identifications of combinatorial substrates (e.g. between meet-only clone data and Pauli-group data) are a separate, positive topic, not needed above and deferred in this paper (subsequently established via δ_m(d_m) = xy ∈ H²(V₄; 𝔽₂) in companion [13], with dynamic Weyl-chart execution and boundary identification in [14]); nothing here depends on them.
- **V₄ / D4 only.** Larger De Morgan lattices are open.
- **Level ≠ degree, on both sides.** The carrier's dec-level and the Clifford level are coefficient/filtration parameters; both obstruction theories are degree-one. Nothing here moves either out of degree one.
- **The external anchor is cited, not re-proved.** All claims about the CSS framework are statement-level citations of [1] (verified against the v2 text); our own computations are confined to the carrier side and to the elementary witness complex of §6.1.

---

## 10. Mechanization and verification

**Lean (structural spine).** The Lean 4 library `SiblingNoGo` (core only; no mathlib, no `native_decide`, no `sorry`, no `axiom` declarations; 27 theorems: 17 axiom-free, 10 with kernel axiom profile within `[propext, Quot.sound]`; no classical choice):

- `NativeLadder` — the order-2 classification in ℤ/2^m and the ladder collapse (Theorems 4.1–4.2) proved **for all m symbolically** (writing 2^m = 2p and reasoning in linear arithmetic; not by enumeration), plus the m = 1 contrast and the persistent-system collapse;
- `TwistedCount` — the twisted-tower counts |Z¹| = 2^{m+1}, |B¹| = 2^{m−1}, |H¹| = 4 certified for m = 1..4 by exhaustive enumeration, plus the general doubling-injectivity lemma behind the B¹ count;
- `NoSingleIso` — the classification |Hom(V₄,𝔽₂)| = 4, the pigeonhole theorem (no five distinct classes), and the exactness principle of Theorem 8.2;
- `CssWitness` — the witness complex: θ_m is a cycle, the Bockstein value is (1,1,1), and (1,1,1) is outside the even-parity plane — uniformly in m (again via p = 2^{m−1}).

See `lean/siblingnogo/` and the frozen per-theorem audit `axcheck.log`.

**Replay (independent).** Three standalone exact-arithmetic scripts (Python, stdlib only), with frozen outputs, all checks passing:

- `replay_native_ladder.py` — the native ladder m = 1..6 (generator-image and reduction tables, the vanishing inverse limit), the Bockstein cocycle of χ and its exact class identification (cohomologous to x² + y² = χ², not a coboundary, not xy);
- `replay_twisted_tower.py` — the twisted tower m = 1..6: |Z¹|, |B¹|, |H¹| = 4 with C₂ ⊕ C₂ structure, the e/d class tables, reductions e ↦ e, d ↦ 0, and connecting maps δ(e) = 0, δ(d) ~ xy by exact 𝔽₂ class comparison (support {(σ,P), (σ,σP), (σP,P), (σP,σP)}, matching Theorem 5.3);
- `replay_gamma_css.py` — the signed-unipotent ladder m = 1..6 (|H¹| = 2, δ nonzero levelwise, ker δ = 0, image of reduction = ker δ = 0: value exists, persistent class impossible — Theorem 8.2 in action) and the witness complex of §6.1 (cycle, Bockstein value (1,1,1), odd parity outside the even-parity plane).

(The replay scripts work in the full inhomogeneous bar complex — not the normalized one — and state so; dimensions of Z², B² differ from normalized conventions while every H-dimension and class-equality verdict agrees.)

---

## 11. Authorship and provenance

The mathematics is the author's, developed inside the author's carrier programme; the quantum-side framework is Haruna's [1] and is cited, not claimed. AI assistance (Anthropic Claude family) was used for the machine-verification layer — the Lean 4 development, the replay scripts, the external-source verification pass, and manuscript preparation — with the Lean 4 kernel as the acceptance gate for that layer. Corrections are invited.

---

## References

[1] J. Haruna, *Homological origin of transversal implementability of logical diagonal gates in quantum CSS codes*, arXiv:2602.14499 (v2, 2026). https://arxiv.org/abs/2602.14499

[2] A. R. Calderbank, P. W. Shor, *Good quantum error-correcting codes exist*, Phys. Rev. A 54 (1996), 1098–1105. doi:10.1103/PhysRevA.54.1098

[3] A. M. Steane, *Multiple particle interference and quantum error correction*, Proc. R. Soc. Lond. A 452 (1996), 2551–2577. doi:10.1098/rspa.1996.0136

[4] D. Gottesman, I. L. Chuang, *Demonstrating the viability of universal quantum computation using teleportation and single-qubit operations*, Nature 402 (1999), 390–393. doi:10.1038/46503

[5] K. S. Brown, *Cohomology of Groups*, Grad. Texts in Math. 87, Springer, 1982. doi:10.1007/978-1-4684-9327-6

[6] A. Adem, R. J. Milgram, *Cohomology of Finite Groups*, 2nd ed., Grundlehren Math. Wiss. 309, Springer, 2004. doi:10.1007/978-3-662-06280-7

[7] C. A. Weibel, *An Introduction to Homological Algebra*, Cambridge Univ. Press, 1994. doi:10.1017/CBO9781139644136

[8] W. C. Yang, *The Price of NOT on D4*, 2026. GitHub: https://github.com/ycmath/price-of-not-on-d4, doi:10.5281/zenodo.21800033

[9] W. C. Yang, *The Cohomological Price of NOT*, 2026. GitHub: https://github.com/ycmath/cohomological-price-of-not, doi:10.5281/zenodo.21774597

[10] W. C. Yang, *Carry and Associator Decouple by Bidegree: the Socle Differential of the Dual-Rail Carrier*, 2026. GitHub: https://github.com/ycmath/carry-bidegree-decoupling, doi:10.5281/zenodo.21869439

[11] W. C. Yang, *No Genuine Degree-Three De Morgan Cohomology of the Dual-Rail Carrier, in Either Characteristic*, 2026. GitHub: https://github.com/ycmath/demorgan-degree-three-no-go, doi:10.5281/zenodo.21868927

[12] N. D. Belnap, *A useful four-valued logic*, in: J. M. Dunn, G. Epstein (eds.), Modern Uses of Multiple-Valued Logic, Reidel, 1977, pp. 5–37. doi:10.1007/978-94-010-1161-7_2

[13] W. C. Yang, *From the Twisted Carry Defect to the Weyl–Clifford Operator Atlas: Central-Extension Realization, 𝔽₄ Graeco-Latin Interleaving, and Epistemic Dual-Rail Holography*, 2026. GitHub: https://github.com/ycmath/dual-rail-weyl-clifford-atlas, doi:10.5281/zenodo.24722511

[14] W. C. Yang, *Native Phase-Polynomial Execution, Optimal Deep Boundary Identification, and the Single-Hadamard Mixing Dichotomy on the Flat Weyl Operator Chart*, 2026. GitHub: https://github.com/ycmath/weyl-chart-boundary-identification, doi:10.5281/zenodo.24722581

Series hub: https://github.com/ycmath/dual-rail-carrier-program