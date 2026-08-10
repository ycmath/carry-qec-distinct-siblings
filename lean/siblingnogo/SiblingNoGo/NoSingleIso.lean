/-
  SiblingNoGo.NoSingleIso — the counting half of the No-Single-Iso theorem:
  H^1(V4; F2) = Hom(V4, F2) has exactly four elements, so no injective
  assignment of five or more distinct levels to single degree-1 classes
  exists (pigeonhole), and any level-independent assignment collapses the
  level data.

  Also the exactness principle used by the tower half: if the image of the
  reduction equals the kernel of the connecting map, then every class in
  the image of the reduction has zero connecting obstruction.

  Core Lean 4 only.
-/

namespace SiblingNoGo

abbrev G := Bool × Bool

def gadd (x y : G) : G := (xor x.1 y.1, xor x.2 y.2)

def IsHom (f : G → Bool) : Prop :=
  ∀ x y : G, f (gadd x y) = xor (f x) (f y)

def linForm (c1 c2 : Bool) (g : G) : Bool :=
  xor (c1 && g.1) (c2 && g.2)

instance decForallG {p : G → Prop} [DecidablePred p] : Decidable (∀ x : G, p x) :=
  decidable_of_iff
      (p (false, false) ∧ p (false, true) ∧ p (true, false) ∧ p (true, true))
    ⟨fun ⟨h1, h2, h3, h4⟩ x =>
       match x with
       | (false, false) => h1
       | (false, true)  => h2
       | (true, false)  => h3
       | (true, true)   => h4,
     fun h => ⟨h _, h _, h _, h _⟩⟩

instance decForallBool {p : Bool → Prop} [DecidablePred p] :
    Decidable (∀ b : Bool, p b) :=
  decidable_of_iff (p false ∧ p true)
    ⟨fun ⟨h0, h1⟩ b => by cases b <;> assumption,
     fun h => ⟨h false, h true⟩⟩

/-- Every additive map is one of the four linear forms: |Hom(V4,F2)| = 4. -/
theorem hom_classify (f : G → Bool) (h : IsHom f) :
    ∀ g : G, f g = linForm (f (true, false)) (f (false, true)) g := by
  have h0 : f (false, false) = false := by
    have h1 : f (false, false) = xor (f (false, false)) (f (false, false)) :=
      h (false, false) (false, false)
    cases hval : f (false, false)
    · rfl
    · rw [hval] at h1
      exact absurd h1 (by decide)
  have hC : f (true, true) = xor (f (true, false)) (f (false, true)) :=
    h (true, false) (false, true)
  intro g
  cases g with
  | mk a b =>
    cases a <;> cases b
    · calc f (false, false) = false := h0
        _ = linForm (f (true, false)) (f (false, true)) (false, false) := by
              cases f (true, false) <;> cases f (false, true) <;> rfl
    · show f (false, true) = linForm (f (true, false)) (f (false, true)) (false, true)
      cases f (true, false) <;> cases f (false, true) <;> simp [linForm]
    · show f (true, false) = linForm (f (true, false)) (f (false, true)) (true, false)
      cases f (true, false) <;> cases f (false, true) <;> simp [linForm]
    · calc f (true, true) = xor (f (true, false)) (f (false, true)) := hC
        _ = linForm (f (true, false)) (f (false, true)) (true, true) := by
              cases f (true, false) <;> cases f (false, true) <;> rfl

instance decForallFin4 {p : Fin 4 → Prop} [DecidablePred p] :
    Decidable (∀ x : Fin 4, p x) :=
  decidable_of_iff (p 0 ∧ p 1 ∧ p 2 ∧ p 3)
    ⟨fun ⟨h0, h1, h2, h3⟩ x =>
       match x with
       | ⟨0, _⟩ => h0
       | ⟨1, _⟩ => h1
       | ⟨2, _⟩ => h2
       | ⟨3, _⟩ => h3,
     fun h => ⟨h 0, h 1, h 2, h 3⟩⟩

/-- Pigeonhole: five values in the four classes cannot be pairwise distinct —
    no injective encoding of five (or more) levels into H^1(V4;F2). -/
theorem no_five_distinct :
    ∀ a b c d e : Fin 4,
      ¬(a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ a ≠ e ∧ b ≠ c ∧ b ≠ d ∧ b ≠ e ∧
        c ≠ d ∧ c ≠ e ∧ d ≠ e) := by
  decide

/-- The exactness principle: a class in the image of the reduction map has
    zero connecting obstruction (im ρ = ker δ). -/
theorem persistent_zero_obstruction {H K : Type} (ρ : H → Prop) (δ : H → K)
    (zero : K) (exact : ∀ x, ρ x ↔ δ x = zero) :
    ∀ x, ρ x → δ x = zero := fun x hx => (exact x).mp hx

end SiblingNoGo
