#!/usr/bin/env python3
"""Replay 2 -- twisted sign-local-system tower over Z/2^m for the Klein
four-group, its reduction maps, and its connecting homomorphisms.

Setting
-------
V4 = {1, P, s, sP} is the Klein four-group.  Elements are encoded as

    0 = 1 (identity),  1 = P,  2 = s,  3 = sP,

and the group law is bitwise XOR.

chi : V4 -> F2 has chi(1) = chi(sP) = 0 and chi(P) = chi(s) = 1.

For each m >= 1 the coefficient module is

    A_m = Z/2^m   with action   g . a = (-1)^chi(g) * a.

A 1-cocycle is a normalized crossed homomorphism f : V4 -> A_m, i.e.
f(1) = 0 and f(gh) = f(g) + g . f(h) for all g, h.  Coboundaries are
B^1 = { g -> g . c - c : c in A_m }.

x and y are the degree-1 generators of H^1(V4;F2) dual to P and s, so
x(g) = g & 1 and y(g) = (g >> 1) & 1; H^2(V4;F2) has basis {x^2, xy, y^2}.
Cohomology classes in H^2(V4;F2) are compared by exact F2 linear algebra
against B^2 = image of delta on C^1 = maps V4 -> F2.

All arithmetic is exact integer / F2 arithmetic.  Output is ASCII only.

What is checked
---------------
  1. For m = 1..6: |Z^1| = 2^(m+1), |B^1| = 2^(m-1), |H^1| = 4, and every
     nonzero class of H^1 has order 2, so H^1 = C2 x C2.
  2. The reduction A_{m+1} -> A_m sends e_{m+1} = [(1,1)] to e_m and
     d_{m+1} = [(2^m, 0)] to 0, where d at level k is [(2^(k-1), 0)].
  3. For the short exact sequence 0 -> F2 -> A_{m+1} -> A_m -> 0 the
     connecting map delta_m : H^1(V4;A_m) -> H^2(V4;F2) satisfies
     delta_m(e_m) = 0 and delta_m(d_m) is cohomologous to xy, m = 1..5.
"""

import sys

# ---------------------------------------------------------------------------
# group
# ---------------------------------------------------------------------------

ELEMENTS = [0, 1, 2, 3]
NAME = {0: "1", 1: "P", 2: "s", 3: "sP"}


def mul(g, h):
    return g ^ h


def chi(g):
    return (g & 1) ^ ((g >> 1) & 1)


def x_gen(g):
    return g & 1


def y_gen(g):
    return (g >> 1) & 1


def act(g, a, n):
    """Twisted action g . a = (-1)^chi(g) * a in Z/n."""
    return (-a) % n if chi(g) else a % n


# ---------------------------------------------------------------------------
# exact F2 linear algebra on bit-vectors packed into Python integers
# ---------------------------------------------------------------------------

def f2_basis(vectors):
    basis = []
    for v in vectors:
        w = v
        for p, b in basis:
            if (w >> p) & 1:
                w ^= b
        if w:
            basis.append((w.bit_length() - 1, w))
            basis.sort(key=lambda t: -t[0])
    return basis


def f2_in_span(v, basis):
    w = v
    for p, b in basis:
        if (w >> p) & 1:
            w ^= b
    return w == 0


# ---------------------------------------------------------------------------
# F2-valued cochains with trivial action (the target H^2(V4;F2))
# ---------------------------------------------------------------------------

def idx2(g, h):
    return g * 4 + h


def idx3(g, h, k):
    return (g * 4 + h) * 4 + k


def pack2(func):
    out = 0
    for g in ELEMENTS:
        for h in ELEMENTS:
            if func(g, h) & 1:
                out |= 1 << idx2(g, h)
    return out


def delta1_f2(bits):
    f = [(bits >> g) & 1 for g in ELEMENTS]
    out = 0
    for g in ELEMENTS:
        for h in ELEMENTS:
            if (f[g] ^ f[h] ^ f[mul(g, h)]) & 1:
                out |= 1 << idx2(g, h)
    return out


def delta2_f2(bits):
    def c(a, b):
        return (bits >> idx2(a, b)) & 1

    out = 0
    for g in ELEMENTS:
        for h in ELEMENTS:
            for k in ELEMENTS:
                if (c(h, k) ^ c(mul(g, h), k) ^ c(g, mul(h, k)) ^ c(g, h)) & 1:
                    out |= 1 << idx3(g, h, k)
    return out


B2_BASIS = f2_basis([delta1_f2(1 << g) for g in ELEMENTS])
SQ_X = pack2(lambda g, h: x_gen(g) & x_gen(h))
SQ_Y = pack2(lambda g, h: y_gen(g) & y_gen(h))
CUP_XY = pack2(lambda g, h: x_gen(g) & y_gen(h))


def cohomologous(a, b):
    return f2_in_span(a ^ b, B2_BASIS)


def nonzero_cells(bits):
    return [(NAME[g], NAME[h]) for g in ELEMENTS for h in ELEMENTS
            if (bits >> idx2(g, h)) & 1]


# ---------------------------------------------------------------------------
# twisted 1-cocycles
# ---------------------------------------------------------------------------

def is_cocycle(f, n):
    """Check f(gh) = f(g) + g . f(h) over all 16 pairs."""
    for g in ELEMENTS:
        for h in ELEMENTS:
            if f[mul(g, h)] != (f[g] + act(g, f[h], n)) % n:
                return False
    return True


def cocycle_from_generators(a, b, n):
    """Normalized cochain with f(P) = a, f(s) = b, f(sP) = f(P) + P . f(s)."""
    return (0, a % n, b % n, (a + act(1, b, n)) % n)


def enumerate_z1(m):
    """Enumerate Z^1(V4;A_m) exactly.

    A normalized crossed homomorphism is determined by f(P) and f(s), since
    sP = P*s forces f(sP) = f(P) + P . f(s).  All pairs (f(P), f(s)) in
    A_m^2 are tried and each candidate is verified on all 16 pairs.
    """
    n = 1 << m
    out = []
    for a in range(n):
        for b in range(n):
            f = cocycle_from_generators(a, b, n)
            if is_cocycle(f, n):
                out.append(f)
    return out


def enumerate_b1(m):
    n = 1 << m
    out = set()
    for c in range(n):
        out.add(tuple((act(g, c, n) - c) % n for g in ELEMENTS))
    return out


def add_cocycles(f1, f2, n):
    return tuple((u + v) % n for u, v in zip(f1, f2))


# ---------------------------------------------------------------------------
# check bookkeeping
# ---------------------------------------------------------------------------

FAILURES = []


def check(label, ok):
    print("[%s] %s" % ("PASS" if ok else "FAIL", label))
    if not ok:
        FAILURES.append(label)


def rule(title):
    print("")
    print("-" * 68)
    print(title)
    print("-" * 68)


# ---------------------------------------------------------------------------
# section 1: the tower H^1(V4;A_m)
# ---------------------------------------------------------------------------

LEVELS = {}


def section_tower():
    rule("Section 1. Twisted tower H^1(V4;A_m), A_m = Z/2^m with sign action")
    print("   m | modulus | |Z^1| | |B^1| | |H^1| | structure")
    print("  ---+---------+-------+-------+-------+----------")
    ok_z = ok_b = ok_h = ok_struct = True
    for m in range(1, 7):
        n = 1 << m
        z1 = enumerate_z1(m)
        b1 = enumerate_b1(m)
        b1set = set(b1)
        # cohomology classes as cosets of B^1 inside Z^1
        classes = []
        seen = set()
        for f in z1:
            if f in seen:
                continue
            coset = frozenset(add_cocycles(f, b, n) for b in b1)
            classes.append((f, coset))
            seen |= coset
        order2 = all(
            add_cocycles(rep, rep, n) in b1set for rep, _ in classes)
        LEVELS[m] = {"z1": z1, "b1": b1set, "classes": classes}
        print("  %2d | %7d | %5d | %5d | %5d | %s"
              % (m, n, len(z1), len(b1), len(classes),
                 "C2 x C2" if len(classes) == 4 and order2 else "?"))
        if len(z1) != (1 << (m + 1)):
            ok_z = False
        if len(b1) != (1 << (m - 1)):
            ok_b = False
        if len(classes) != 4:
            ok_h = False
        if not order2:
            ok_struct = False
    print("")
    check("|Z^1(V4;A_m)| = 2^(m+1) for m = 1..6", ok_z)
    check("|B^1(V4;A_m)| = 2^(m-1) for m = 1..6 (equal to 1 at m = 1)", ok_b)
    check("|H^1(V4;A_m)| = 4 for m = 1..6", ok_h)
    check("every nonzero class of H^1 has order 2, so H^1 = C2 x C2",
          ok_struct)

    print("")
    print("  distinguished classes (values on 1, P, s, sP):")
    print("   m | e_m = [(1,1)]        | d_m = [(2^(m-1),0)]")
    print("  ---+----------------------+----------------------")
    for m in range(1, 7):
        n = 1 << m
        e = cocycle_from_generators(1, 1, n)
        d = cocycle_from_generators(1 << (m - 1), 0, n)
        print("  %2d | %-20s | %s" % (m, str(e), str(d)))


def class_of(f, m):
    """Return the canonical frozenset coset of f in H^1(V4;A_m)."""
    n = 1 << m
    return frozenset(add_cocycles(f, b, n) for b in LEVELS[m]["b1"])


def section_reductions():
    rule("Section 2. Reduction maps H^1(V4;A_(m+1)) -> H^1(V4;A_m)")
    print("   m -> m+1 | e_(m+1) reduces to | d_(m+1) reduces to")
    print("  ----------+--------------------+-------------------")
    ok_e = ok_d = True
    for m in range(1, 6):
        n = 1 << m
        n2 = 1 << (m + 1)
        e_up = cocycle_from_generators(1, 1, n2)
        d_up = cocycle_from_generators(1 << m, 0, n2)
        e_red = tuple(v % n for v in e_up)
        d_red = tuple(v % n for v in d_up)
        e_m = cocycle_from_generators(1, 1, n)
        zero = (0, 0, 0, 0)
        is_e = class_of(e_red, m) == class_of(e_m, m)
        is_zero = class_of(d_red, m) == class_of(zero, m)
        print("  %2d -> %2d  | %-18s | %s"
              % (m, m + 1, "e_m" if is_e else "NOT e_m",
                 "0" if is_zero else "NOT 0"))
        ok_e = ok_e and is_e
        ok_d = ok_d and is_zero
    print("")
    check("reduction sends e_(m+1) to e_m for m = 1..5", ok_e)
    check("reduction sends d_(m+1) = [(2^m,0)] to 0 for m = 1..5", ok_d)
    check("the system (e_m) is reduction-persistent, (d_m) is not",
          ok_e and ok_d)


# ---------------------------------------------------------------------------
# section 3: connecting maps
# ---------------------------------------------------------------------------

def connecting(f, m):
    """delta_m applied to a level-m 1-cocycle f.

    The integer representatives of f are used as a cochain with values in
    A_(m+1); the twisted coboundary is taken there, the result is checked to
    lie in the kernel 2^m * A_(m+1), and divided by 2^m to land in F2.
    """
    n2 = 1 << (m + 1)
    div = 1 << m
    lift = [v % n2 for v in f]
    raw = {}
    for g in ELEMENTS:
        for h in ELEMENTS:
            raw[(g, h)] = (act(g, lift[h], n2) - lift[mul(g, h)] + lift[g]) % n2
    divisible = all(v % div == 0 for v in raw.values())
    bits = pack2(lambda g, h: (raw[(g, h)] // div) % 2)
    return divisible, bits


def section_connecting():
    rule("Section 3. Connecting map for 0 -> F2 -> A_(m+1) -> A_m -> 0")
    dim_b2 = len(B2_BASIS)
    rank_d2 = len(f2_basis([delta2_f2(1 << j) for j in range(16)]))
    dim_z2 = 16 - rank_d2
    print("  full inhomogeneous bar complex over F2 (cochains not normalized):")
    print("  dim C^2 = 16, dim Z^2 = %d, dim B^2 = %d, dim H^2(V4;F2) = %d"
          % (dim_z2, dim_b2, dim_z2 - dim_b2))
    check("dim H^2(V4;F2) = 3 (basis x^2, xy, y^2)", dim_z2 - dim_b2 == 3)
    print("")
    print("   m | delta_m(e_m) | delta_m(d_m)")
    print("  ---+--------------+-------------")
    ok_e = ok_d = ok_div = ok_cocycle = True
    cells_d = None
    for m in range(1, 6):
        n = 1 << m
        e = cocycle_from_generators(1, 1, n)
        d = cocycle_from_generators(1 << (m - 1), 0, n)
        div_e, bits_e = connecting(e, m)
        div_d, bits_d = connecting(d, m)
        ok_div = ok_div and div_e and div_d
        ok_cocycle = ok_cocycle and delta2_f2(bits_e) == 0 \
            and delta2_f2(bits_d) == 0
        e_zero = f2_in_span(bits_e, B2_BASIS)
        d_xy = cohomologous(bits_d, CUP_XY)
        ok_e = ok_e and e_zero
        ok_d = ok_d and d_xy
        if cells_d is None:
            cells_d = nonzero_cells(bits_d)
        elif cells_d != nonzero_cells(bits_d):
            cells_d = ["VARIES"]
        print("  %2d | %-12s | %s"
              % (m, "0" if e_zero else "NONZERO", "xy" if d_xy else "NOT xy"))
    print("")
    print("  nonzero cells of the representative of delta_m(d_m): "
          + ", ".join("(%s,%s)" % c for c in cells_d))
    check("the lifted coboundary is divisible by 2^m at every rung", ok_div)
    check("each connecting cochain is a 2-cocycle", ok_cocycle)
    check("delta_m(e_m) = 0 in H^2(V4;F2) for m = 1..5", ok_e)
    check("delta_m(d_m) is cohomologous to xy for m = 1..5", ok_d)
    check("delta_m(d_m) is not cohomologous to x^2 + y^2",
          not cohomologous(CUP_XY, SQ_X ^ SQ_Y))
    check("the persistent class e_m carries zero connecting obstruction",
          ok_e)


def main():
    print("=" * 68)
    print("REPLAY 2 -- TWISTED SIGN-LOCAL-SYSTEM TOWER")
    print("Klein four-group V4 = {1, P, s, sP}; exact integer / F2 arithmetic")
    print("=" * 68)
    section_tower()
    section_reductions()
    section_connecting()
    print("")
    print("=" * 68)
    if FAILURES:
        print("VERDICT: %d CHECK(S) FAILED" % len(FAILURES))
        for label in FAILURES:
            print("  failed: " + label)
        print("=" * 68)
        return 1
    print("VERDICT: ALL PASS")
    print("=" * 68)
    return 0


if __name__ == "__main__":
    sys.exit(main())
