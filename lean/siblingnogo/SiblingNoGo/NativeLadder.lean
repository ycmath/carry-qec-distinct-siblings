/-
  SiblingNoGo.NativeLadder — the native coefficient ladder stops at m = 1,
  for ALL m ≥ 2 (symbolic, not enumerative):

  In Z/2^m, the elements of order dividing 2 are exactly {0, 2^(m-1)}
  (the image set of any homomorphism from an exponent-2 group), and for
  m ≥ 2 the nonzero one, 2^(m-1), is even — so every generator image
  reduces to 0 mod 2, and the reduction H^1(V4; Z/2^m) → H^1(V4; F2)
  has zero image.

  We represent a residue a ∈ Z/2^m by a natural number a < 2^m, writing
  p = 2^(m-1) so that 2^m = 2p; the statements are then pure arithmetic
  in (a, p), uniform in m.

  Core Lean 4 only.
-/

namespace SiblingNoGo

/-- For m ≥ 1, 2^m = 2 * 2^(m-1). -/
theorem pow_split (m : Nat) (h : 1 ≤ m) : 2 ^ m = 2 * 2 ^ (m - 1) := by
  cases m with
  | zero => omega
  | succ k =>
    simp only [Nat.succ_sub_one]
    rw [Nat.pow_succ, Nat.mul_comm]

/-- Order-2 classification in Z/2^m (with p = 2^(m-1) > 0):
    a residue a < 2p with 2a ≡ 0 (mod 2p) is 0 or p. -/
theorem order_two_classification (p a : Nat) (_hp : 0 < p) (ha : a < 2 * p)
    (h2 : (2 * a) % (2 * p) = 0) : a = 0 ∨ a = p := by
  obtain ⟨k, hk⟩ := Nat.dvd_of_mod_eq_zero h2
  cases k with
  | zero =>
    rw [Nat.mul_zero] at hk
    omega
  | succ k1 =>
    cases k1 with
    | zero =>
      rw [Nat.mul_one] at hk
      omega
    | succ k2 =>
      exfalso
      have hge : 2 * p * 2 ≤ 2 * p * (k2 + 1 + 1) :=
        Nat.mul_le_mul_left (2 * p) (by omega)
      omega

/-- For m ≥ 2, the nonzero order-2 residue p = 2^(m-1) is even. -/
theorem halfpow_even (m : Nat) (h : 2 ≤ m) : 2 ^ (m - 1) % 2 = 0 := by
  have h1 : 1 ≤ m - 1 := by omega
  have := pow_split (m - 1) h1
  omega

/-- The ladder statement, assembled: for m ≥ 2, every order-2 residue of
    Z/2^m reduces to 0 mod 2. (Generator images of any homomorphism from
    an exponent-2 group are order-2 residues; hence the mod-2 reduction of
    every such homomorphism is the zero character.) -/
theorem native_ladder_stops (m a : Nat) (hm : 2 ≤ m) (ha : a < 2 ^ m)
    (h2 : (2 * a) % (2 ^ m) = 0) : a % 2 = 0 := by
  have h1 : 1 ≤ m := by omega
  have hsplit := pow_split m h1
  have hp : 0 < 2 ^ (m - 1) := Nat.two_pow_pos (m - 1)
  rw [hsplit] at ha h2
  rcases order_two_classification (2 ^ (m - 1)) a hp ha h2 with h | h
  · omega
  · have heven := halfpow_even m hm
    omega

/-- Contrast at m = 1: in Z/2 the nonzero order-2 residue is 1, which does
    NOT reduce to 0 — the ladder genuinely starts. -/
theorem m1_nonzero : (1 : Nat) % 2 = 1 := rfl

/-- The compatible-system collapse: the order-2 residues of Z/2^(m+1) are
    {0, 2p} (p = 2^(m-1), so 2p = 2^m), and BOTH reduce to 0 in Z/2^m = Z/2p.
    Hence no nonzero persistent system exists in the native ladder. -/
theorem no_persistent_nonzero (p b : Nat) (hb : b = 0 ∨ b = 2 * p) :
    b % (2 * p) = 0 := by
  rcases hb with h | h <;> subst h
  · exact Nat.zero_mod _
  · exact Nat.mod_self _

end SiblingNoGo
