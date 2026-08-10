/-
  SiblingNoGo.CssWitness — the fixed-boundary Bockstein witness:
  the 3x3 even-parity check matrix H_X, the cycle theta_m = 2^(m-1)*(1,1,1),
  its Bockstein value (1,1,1), and the nonmembership of (1,1,1) in the
  even-parity plane (the mod-2 column span of H_X).

  Uniform in m: with p = 2^(m-1) (so 2^m = 2p), H_X * (p,p,p) = (2p,2p,2p),
  a cycle mod 2p, and the Bockstein value is (2p)/(2p) * (1,1,1) = (1,1,1).

  Core Lean 4 only.
-/

namespace SiblingNoGo

/-- H_X rows: (1,1,0), (1,0,1), (0,1,1). Application to (a,b,c). -/
def hx (a b c : Nat) : Nat × Nat × Nat := (a + b, a + c, b + c)

/-- theta_m = (p, p, p) is a cycle mod 2p: each coordinate of H_X·theta
    is 2p ≡ 0. -/
theorem theta_is_cycle (p : Nat) :
    (hx p p p).1 % (2 * p) = 0 ∧ (hx p p p).2.1 % (2 * p) = 0 ∧
      (hx p p p).2.2 % (2 * p) = 0 := by
  have hpp : p + p = 2 * p := by omega
  refine ⟨?_, ?_, ?_⟩ <;> simp only [hx] <;> rw [hpp] <;> exact Nat.mod_self _

/-- The Bockstein value: each coordinate of H_X·theta divided by 2p is 1,
    and 1 % 2 = 1 — the value vector is (1,1,1) mod 2. -/
theorem bockstein_value (p : Nat) (hp : 0 < p) :
    (hx p p p).1 / (2 * p) % 2 = 1 ∧ (hx p p p).2.1 / (2 * p) % 2 = 1 ∧
      (hx p p p).2.2 / (2 * p) % 2 = 1 := by
  have hpp : p + p = 2 * p := by omega
  have hdiv : (2 * p) / (2 * p) = 1 := Nat.div_self (by omega)
  refine ⟨?_, ?_, ?_⟩ <;> simp only [hx] <;> rw [hpp, hdiv]

/-- (1,1,1) is not in the F2 span of the columns (1,1,0),(1,0,1),(0,1,1):
    the even-parity plane misses the odd-parity vector. All 8 combinations. -/
theorem not_in_even_plane :
    ∀ x y z : Bool,
      ¬(xor x y = true ∧ xor x z = true ∧ xor y z = true) := by
  decide

/-- The parity invariant, stated cleanly: every F2 combination of the three
    columns has even total weight, while (1,1,1) has odd weight. -/
def wt (a b c : Bool) : Nat :=
  (if a then 1 else 0) + (if b then 1 else 0) + (if c then 1 else 0)

theorem span_even_parity :
    ∀ x y z : Bool,
      wt (xor x y) (xor x z) (xor y z) % 2 = 0 := by
  decide

theorem target_odd_parity : wt true true true % 2 = 1 := by decide

end SiblingNoGo
