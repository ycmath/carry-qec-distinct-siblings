/-
  SiblingNoGo.TwistedCount — the twisted tower H^1(V4; Z/2^m_chi):
  finite certification of the cocycle/coboundary counts for m = 1..4.

  A normalized crossed homomorphism f : V4 → A_m is determined by
  (a, b) = (f(P), f(sigma)); the V4-relations reduce the cocycle condition
  to 2(a - b) ≡ 0 (mod 2^m). Coboundaries are {(t, t) : t ∈ 2·A_m}.
  So |Z^1| = 2^(m+1), |B^1| = 2^(m-1) (1 at m = 1), |H^1| = 4.

  The counts below enumerate pairs (a, b) ∈ (Z/2^m)^2 directly; the
  general-m algebra is proved in the paper's text.

  Core Lean 4 only.
-/

namespace SiblingNoGo

/-- Number of (a,b) ∈ (Z/N)² with 2(a−b) ≡ 0 mod N. -/
def z1count (N : Nat) : Nat :=
  ((List.range N).map (fun a =>
    ((List.range N).filter (fun b => (2 * (a + N - b)) % N == 0)).length)).foldl (·+·) 0

/-- Number of distinct coboundary pairs {(t,t) : t ∈ 2·Z/N}. -/
def b1count (N : Nat) : Nat :=
  (((List.range N).map (fun t => (2 * t) % N)).eraseDups).length

theorem z1_m1 : z1count 2 = 4 := by decide
theorem z1_m2 : z1count 4 = 8 := by decide
theorem z1_m3 : z1count 8 = 16 := by decide
theorem z1_m4 : z1count 16 = 32 := by decide

theorem b1_m1 : b1count 2 = 1 := by decide
theorem b1_m2 : b1count 4 = 2 := by decide
theorem b1_m3 : b1count 8 = 4 := by decide
theorem b1_m4 : b1count 16 = 8 := by decide

/-- |H^1| = |Z^1| / |B^1| = 4 at every checked level. -/
theorem h1_card_m1 : z1count 2 / b1count 2 = 4 := by decide
theorem h1_card_m2 : z1count 4 / b1count 4 = 4 := by decide
theorem h1_card_m3 : z1count 8 / b1count 8 = 4 := by decide
theorem h1_card_m4 : z1count 16 / b1count 16 = 4 := by decide

/-- The general-m coboundary shape: 2·(Z/2^m) has exactly 2^(m-1) elements
    (with p = 2^(m-1), the doubles mod 2p are the even residues {0,2,…,2p−2}).
    Stated arithmetically: the map t ↦ 2t mod 2p, restricted to t < p, is
    injective and surjects onto the even residues. -/
theorem doubles_inj (p t s : Nat) (ht : t < p) (hs : s < p)
    (h : (2 * t) % (2 * p) = (2 * s) % (2 * p)) : t = s := by
  rw [Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt (by omega)] at h
  omega

end SiblingNoGo
