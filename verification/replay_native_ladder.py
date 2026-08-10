#!/usr/bin/env python3
"""Replay 1 -- native untwisted coefficient ladder over Z/2^m for the Klein
four-group, and the first Bockstein of the character chi.

Setting
-------
V4 = {1, P, s, sP} is the Klein four-group.  Elements are encoded as

    0 = 1 (identity),  1 = P,  2 = s,  3 = sP,

and the group law is bitwise XOR (V4 is elementary abelian of rank 2).

chi : V4 -> F2 is the character with

    chi(1) = chi(sP) = 0,   chi(P) = chi(s) = 1.

x and y denote the degree-1 generators of H^1(V4;F2) dual to P and s:

    x(g) = g & 1,   y(g) = (g >> 1) & 1,   so chi = x + y.

H^2(V4;F2) is the degree-2 part of F2[x,y], with basis {x^2, xy, y^2}.

Cochains are inhomogeneous (bar) cochains with trivial coefficient action.
Cohomology classes are compared by exact F2 linear algebra: two 2-cocycles
are cohomologous iff their difference lies in B^2 = image of the coboundary
delta : C^1 -> C^2, where C^1 is the space of all maps V4 -> F2.

All arithmetic is exact integer / F2 arithmetic.  Output is ASCII only.

What is checked
---------------
  1. chi is a homomorphism and equals x + y pointwise.
  2. For m = 1..6, Hom(V4, Z/2^m) is enumerated exactly; generator images
     lie in {0, 2^(m-1)} and for m >= 2 they all reduce to 0 mod 2, so the
     reduction map H^1(V4;Z/2^m) -> H^1(V4;F2) has zero image.
  3. The inverse limit of the native ladder is 0: every compatible system
     along m = 1..6 has all reduced coordinates equal to 0.
  4. The first Bockstein beta(chi) is computed from the integer lift of chi
     with values in {0,1}; it is nonzero exactly on the four pairs
     (P,P), (P,s), (s,P), (s,s), and is cohomologous to x^2 + y^2 = chi^2.
"""

import sys

# ---------------------------------------------------------------------------
# group
# ---------------------------------------------------------------------------

ELEMENTS = [0, 1, 2, 3]
NAME = {0: "1", 1: "P", 2: "s", 3: "sP"}


def mul(g, h):
    """Group law of V4 (elementary abelian of rank 2)."""
    return g ^ h


def chi(g):
    return (g & 1) ^ ((g >> 1) & 1)


def x_gen(g):
    return g & 1


def y_gen(g):
    return (g >> 1) & 1


# ---------------------------------------------------------------------------
# exact F2 linear algebra on bit-vectors packed into Python integers
# ---------------------------------------------------------------------------

def f2_basis(vectors):
    """Return a list of (pivot, vector) in strictly decreasing pivot order."""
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
# F2-valued cochains with trivial action
# ---------------------------------------------------------------------------

def idx1(g):
    return g


def idx2(g, h):
    return g * 4 + h


def idx3(g, h, k):
    return (g * 4 + h) * 4 + k


def pack2(func):
    """Pack a function (g,h) -> F2 into a 16-bit integer."""
    out = 0
    for g in ELEMENTS:
        for h in ELEMENTS:
            if func(g, h) & 1:
                out |= 1 << idx2(g, h)
    return out


def delta1(cochain_bits):
    """(delta f)(g,h) = f(g) + f(h) + f(gh) over F2."""
    f = [(cochain_bits >> idx1(g)) & 1 for g in ELEMENTS]
    out = 0
    for g in ELEMENTS:
        for h in ELEMENTS:
            if (f[g] ^ f[h] ^ f[mul(g, h)]) & 1:
                out |= 1 << idx2(g, h)
    return out


def delta2(cochain_bits):
    """(delta c)(g,h,k) = c(h,k) + c(gh,k) + c(g,hk) + c(g,h) over F2."""
    def c(a, b):
        return (cochain_bits >> idx2(a, b)) & 1

    out = 0
    for g in ELEMENTS:
        for h in ELEMENTS:
            for k in ELEMENTS:
                v = c(h, k) ^ c(mul(g, h), k) ^ c(g, mul(h, k)) ^ c(g, h)
                if v & 1:
                    out |= 1 << idx3(g, h, k)
    return out


B2_BASIS = f2_basis([delta1(1 << g) for g in ELEMENTS])


def cohomologous(a_bits, b_bits):
    return f2_in_span(a_bits ^ b_bits, B2_BASIS)


def nonzero_cells(bits):
    return [(NAME[g], NAME[h]) for g in ELEMENTS for h in ELEMENTS
            if (bits >> idx2(g, h)) & 1]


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
# section 0: the character
# ---------------------------------------------------------------------------

def section_character():
    rule("Section 0. The group V4 and the character chi")
    print("  element :  " + "  ".join("%3s" % NAME[g] for g in ELEMENTS))
    print("  chi     :  " + "  ".join("%3d" % chi(g) for g in ELEMENTS))
    print("  x       :  " + "  ".join("%3d" % x_gen(g) for g in ELEMENTS))
    print("  y       :  " + "  ".join("%3d" % y_gen(g) for g in ELEMENTS))
    print("")
    ok = all(chi(mul(g, h)) == (chi(g) ^ chi(h))
             for g in ELEMENTS for h in ELEMENTS)
    check("chi is a homomorphism V4 -> F2", ok)
    check("chi = x + y pointwise",
          all(chi(g) == (x_gen(g) ^ y_gen(g)) for g in ELEMENTS))
    check("kernel of chi is {1, sP}",
          sorted(g for g in ELEMENTS if chi(g) == 0) == [0, 3])


# ---------------------------------------------------------------------------
# section 1: Hom(V4, Z/2^m)
# ---------------------------------------------------------------------------

def homs(m):
    """Enumerate Hom(V4, Z/2^m) exactly.

    A homomorphism is determined by the images of the generators P and s, so
    all pairs (theta(P), theta(s)) in (Z/2^m)^2 are tried; the candidate is
    then verified against the full 4 x 4 multiplication table.
    """
    n = 1 << m
    found = []
    for a in range(n):
        for b in range(n):
            theta = {0: 0, 1: a, 2: b, 3: (a + b) % n}
            good = True
            for g in ELEMENTS:
                for h in ELEMENTS:
                    if theta[mul(g, h)] != (theta[g] + theta[h]) % n:
                        good = False
                        break
                if not good:
                    break
            if good:
                found.append(theta)
    return found


def section_native_ladder():
    rule("Section 1. Native untwisted ladder Hom(V4, Z/2^m), m = 1..6")
    print("   m | modulus | #Hom | generator images | images mod 2")
    print("  ---+---------+------+------------------+-------------")
    all_homs = {}
    ok_images = True
    ok_count = True
    ok_reduce = True
    for m in range(1, 7):
        n = 1 << m
        hs = homs(m)
        all_homs[m] = hs
        gen_vals = sorted({t[g] for t in hs for g in (1, 2)})
        mod2 = sorted({v % 2 for v in gen_vals})
        print("  %2d | %7d | %4d | %-16s | %s"
              % (m, n, len(hs),
                 "{" + ", ".join(str(v) for v in gen_vals) + "}",
                 "{" + ", ".join(str(v) for v in mod2) + "}"))
        if gen_vals != sorted({0, (1 << (m - 1)) % n}):
            ok_images = False
        if len(hs) != 4:
            ok_count = False
        if m >= 2 and mod2 != [0]:
            ok_reduce = False
    print("")
    check("each level has exactly 4 homomorphisms (|Hom| = 4)", ok_count)
    check("generator images lie in {0, 2^(m-1)} for m = 1..6", ok_images)
    check("for m >= 2 every generator image reduces to 0 mod 2", ok_reduce)
    check("reduction H^1(V4;Z/2^m) -> H^1(V4;F2) has zero image for m >= 2",
          ok_reduce)

    # image of the level-to-level reduction map
    ok_step = True
    for m in range(1, 6):
        n = 1 << m
        image = {tuple(sorted((g, t[g] % n) for g in ELEMENTS))
                 for t in all_homs[m + 1]}
        zero = tuple(sorted((g, 0) for g in ELEMENTS))
        if image != {zero}:
            ok_step = False
    check("image of Hom(V4;Z/2^(m+1)) -> Hom(V4;Z/2^m) is {0}, m = 1..5",
          ok_step)

    # explicit compatible systems along the chain m = 1..6
    chains = [[t] for t in all_homs[1]]
    for m in range(2, 7):
        n = 1 << (m - 1)
        grown = []
        for ch in chains:
            for t in all_homs[m]:
                if all(t[g] % n == ch[-1][g] for g in ELEMENTS):
                    grown.append(ch + [t])
        chains = grown
    print("")
    print("  compatible systems (theta_1, ..., theta_6): %d" % len(chains))
    ok_chain = all(all(ch[i][g] == 0 for g in ELEMENTS for i in range(5))
                   for ch in chains)
    check("every compatible system has theta_m = 0 for m = 1..5", ok_chain)
    check("inverse limit of the native ladder is 0", ok_chain and ok_step)


# ---------------------------------------------------------------------------
# section 2: the first Bockstein
# ---------------------------------------------------------------------------

def section_bockstein():
    rule("Section 2. First Bockstein beta(chi) from 0 -> Z/2 -> Z/4 -> Z/2 -> 0")
    lift = {g: chi(g) for g in ELEMENTS}          # integer lift with values 0,1
    numerators = {}
    for g in ELEMENTS:
        for h in ELEMENTS:
            numerators[(g, h)] = lift[g] + lift[h] - lift[mul(g, h)]
    check("every numerator lift(g)+lift(h)-lift(gh) is even",
          all(v % 2 == 0 for v in numerators.values()))

    beta = pack2(lambda g, h: (numerators[(g, h)] // 2) % 2)

    print("")
    print("  beta(chi)(g,h), rows indexed by g, columns by h:")
    print("        " + " ".join("%3s" % NAME[h] for h in ELEMENTS))
    for g in ELEMENTS:
        row = " ".join("%3d" % ((beta >> idx2(g, h)) & 1) for h in ELEMENTS)
        print("   %3s  %s" % (NAME[g], row))
    print("")
    cells = nonzero_cells(beta)
    print("  nonzero cells: " + ", ".join("(%s,%s)" % c for c in cells))
    expected = [("P", "P"), ("P", "s"), ("s", "P"), ("s", "s")]
    check("beta(chi) is nonzero exactly on (P,P), (P,s), (s,P), (s,s)",
          sorted(cells) == sorted(expected))
    check("beta(chi) is a 2-cocycle (delta beta = 0)", delta2(beta) == 0)

    # dimensions of the F2 cochain complex
    dim_b2 = len(B2_BASIS)
    rank_d2 = len(f2_basis([delta2(1 << j) for j in range(16)]))
    dim_z2 = 16 - rank_d2
    print("")
    print("  full inhomogeneous bar complex over F2 (cochains not normalized):")
    print("  dim C^2 = 16, dim Z^2 = %d, dim B^2 = %d, dim H^2(V4;F2) = %d"
          % (dim_z2, dim_b2, dim_z2 - dim_b2))
    check("dim H^2(V4;F2) = 3 (basis x^2, xy, y^2)", dim_z2 - dim_b2 == 3)

    sq_x = pack2(lambda g, h: x_gen(g) & x_gen(h))
    sq_y = pack2(lambda g, h: y_gen(g) & y_gen(h))
    cup_xy = pack2(lambda g, h: x_gen(g) & y_gen(h))
    target = sq_x ^ sq_y

    check("beta(chi) is cohomologous to x^2 + y^2", cohomologous(beta, target))
    check("x^2 + y^2 is the class chi^2 (chi = x + y)",
          cohomologous(target, pack2(lambda g, h: chi(g) & chi(h))))
    check("beta(chi) is not a coboundary, i.e. chi^2 != 0 in H^2(V4;F2)",
          not f2_in_span(beta, B2_BASIS))
    check("beta(chi) is not cohomologous to xy", not cohomologous(beta, cup_xy))


def main():
    print("=" * 68)
    print("REPLAY 1 -- NATIVE UNTWISTED LADDER AND FIRST BOCKSTEIN")
    print("Klein four-group V4 = {1, P, s, sP}; exact integer / F2 arithmetic")
    print("=" * 68)
    section_character()
    section_native_ladder()
    section_bockstein()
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
