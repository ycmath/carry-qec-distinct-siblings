# The Dual-Rail Carry and the Bockstein Obstructions of CSS Codes Are Distinct Siblings

**Won Chul Yang** — public edition v1.0 (2026)

DOI: [10.5281/zenodo.21869871](https://doi.org/10.5281/zenodo.21869871)

Part of the [Dual-Rail Carrier Program](https://github.com/ycmath/dual-rail-carrier-program) — the series hub (map, citation DAG, DOIs, release standards).

Two degree-one, 2-primary obstruction theories — the dual-rail carrier's
**carry** (the resolved-face character in H¹(V₄;𝔽₂), realized as the
socle differential of the resolved block) and the **Bockstein
obstructions of transversal diagonal gates** in CSS codes (Haruna,
arXiv:2602.14499) — are genuine *siblings*: same degree, same prime,
towers of ℤ/2^m coefficients on both sides, with the level as a
coefficient depth, not a homological degree. This release proves they
are **distinct** siblings, via a scoped no-go:

- **The native tower stops** (all m, symbolically): every generator
  image in Hom(V₄, ℤ/2^m) lies in {0, 2^{m−1}} and reduces to 0 mod 2
  for m ≥ 2 — no rungs above the first — while the first Bockstein
  β(χ) = χ² = x²+y² ≠ 0. *Obstruction without tower.*
- **The twisted tower absorbs**: H¹(V₄; ℤ/2^m_χ) ≅ C₂⊕C₂ at every
  level with persistent class e_m — but δ_m(e_m) = 0 identically,
  while a CSS-shaped two-term complex (and Haruna's own Steane-code
  computation) has nonzero obstruction. *Tower without obstruction.*
- **No-go theorem**: under six explicitly stated admissibility axioms
  (A–F: substrate extension, phase retention, full V₄-awareness, CSS
  valuation, exact-sequence naturality, obstruction compatibility), no
  functor identifies the carry with the CSS-side Bockstein obstruction.
  Axiom-scoped — the paper states exactly what the theorem does not say.
- **No-single-isomorphism**: H¹(V₄;𝔽₂) has four classes, so no single
  degree-one class encodes the negation-cost levels; and by exactness,
  a reduction-persistent class in any coefficient tower has zero
  connecting obstruction. The level index is irreducible data.

The external anchor (arXiv:2602.14499 v2) was verified at the
definition/theorem level against the published text; all claims about
the CSS framework are statement-level citations, and the paper flags
where its simplified witness differs from the general machinery.

## Contents

```
paper/            the paper (md + LaTeX + PDF, complete proofs)
lean/siblingnogo/ Lean 4 development (core only; no mathlib):
    NativeLadder.lean  order-2 classification + ladder collapse,
                       ALL m symbolically (no enumeration)
    TwistedCount.lean  twisted-tower counts m = 1..4 + doubling lemma
    NoSingleIso.lean   |Hom(V4,F2)| = 4, pigeonhole, exactness principle
    CssWitness.lean    the witness complex, uniformly in m
    axcheck.log        frozen per-theorem #print axioms audit
verification/     independent replays (Python, stdlib only) + frozen
                  outputs:
    replay_native_ladder.py   ladder m=1..6, Bockstein class = x²+y²
    replay_twisted_tower.py   twisted tower m=1..6, δ(e)=0, δ(d)~xy
    replay_gamma_css.py       signed-unipotent ladder m=1..6 + witness
```

## Verification status

- **Lean**: core Lean 4 only (toolchain pinned v4.31.0), no
  `native_decide`, no `sorry`, no `axiom` declarations. 27 theorems:
  17 axiom-free, 10 with kernel axiom profile within
  `[propext, Quot.sound]`; no classical choice. The all-m ladder
  statements are proved by symbolic integer arithmetic, not finite
  enumeration. See `lean/siblingnogo/axcheck.log`.
- **Replays**: three scripts, ALL PASS (frozen `*_RESULTS.out`);
  values agree with the programme-internal computations they reproduce.
- All statements are proved in the text; claims about the CSS framework
  are statement-level citations of arXiv:2602.14499 (v2), verified
  against the published text.

To rebuild the Lean layer:

```
cd lean/siblingnogo
lake build
```

## Scope

Axiom-scoped no-go (not a claim about arbitrary unconstrained
assignments); V₄/D4 only; substrate correspondences deferred here (subsequently established in companion #15, DOI: 10.5281/zenodo.24722511, and #16, DOI: 10.5281/zenodo.24722581); level ≠
degree on both sides.

## Companion releases

- *From the Twisted Carry Defect to the Weyl–Clifford Operator Atlas*:
  https://github.com/ycmath/dual-rail-weyl-clifford-atlas
  (DOI: 10.5281/zenodo.24722511) — positive Weyl–Clifford substrate sequel (§9).
- *Native Phase-Polynomial Execution, Optimal Deep Boundary Identification, and the Single-Hadamard Mixing Dichotomy on the Flat Weyl Operator Chart*:
  https://github.com/ycmath/weyl-chart-boundary-identification
  (DOI: 10.5281/zenodo.24722581) — dynamic Weyl-chart execution & boundary identification sequel.
- *Carry and Associator Decouple by Bidegree*:
  https://github.com/ycmath/carry-bidegree-decoupling
  (DOI: 10.5281/zenodo.21869439) — the carry as socle differential.
- *No Genuine Degree-Three De Morgan Cohomology*:
  https://github.com/ycmath/demorgan-degree-three-no-go
  (DOI: 10.5281/zenodo.21868927) — degree-axis rigidity.
- *The Price of NOT on D4*:
  https://github.com/ycmath/price-of-not-on-d4
  (DOI: 10.5281/zenodo.21800033) — ν = dec (the level filtration).
- *The Cohomological Price of NOT*:
  https://github.com/ycmath/cohomological-price-of-not
  (DOI: 10.5281/zenodo.21774597).

## Authorship & provenance

Won Chul Yang, independent researcher. The mathematics is the author's,
developed inside the author's carrier programme; the quantum-side
framework is Haruna's (arXiv:2602.14499) and is cited, not claimed. AI
assistance (Anthropic Claude family) was used for the
machine-verification layer — the Lean 4 development, the replay
scripts, the external-source verification pass, and manuscript
preparation — with the Lean 4 kernel as the acceptance gate for that
layer. Corrections are invited.

## License

- Lean artifacts and scripts: Apache-2.0 (`LICENSE`)
- Text (paper, README): CC BY 4.0 (`LICENSE-text`)
