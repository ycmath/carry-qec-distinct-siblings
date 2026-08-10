#!/usr/bin/env python3
"""Replay 3 -- rank-2 signed-unipotent coefficient tower for the Klein
four-group, and a small chain-complex Bockstein witness.

Part A: the coefficient tower
-----------------------------
V4 = {1, P, s, sP} is the Klein four-group.  Elements are encoded as

    0 = 1 (identity),  1 = P,  2 = s,  3 = sP,

and the group law is bitwise XOR.

For each m >= 1 the coefficient module is K_m = (Z/2^m)^2 with the action

    P  acts by the matrix [[1, 1], [0, -1]] mod 2^m,
    s  acts by the identity matrix,

so sP = P*s acts by the same matrix as P.  Both matrices square to the
identity and commute, so this is a genuine V4-module for every m.  At m = 1
the matrix of P reduces to [[1, 1], [0, 1]], the unipotent action.

A 1-cocycle is a normalized crossed homomorphism f : V4 -> K_m, i.e.
f(1) = 0 and f(gh) = f(g) + g . f(h) for all g, h.  Coboundaries are
B^1 = { g -> g . c - c : c in K_m }.

For the short exact sequence of V4-modules

    0 -> K_1 --(multiplication by 2^m)--> K_(m+1) -> K_m -> 0,

the connecting map delta_m : H^1(V4;K_m) -> H^2(V4;K_1) is computed by
lifting a 1-cocycle to a K_(m+1)-valued cochain, taking the twisted
coboundary there, and dividing by 2^m.  Classes in H^2(V4;K_1) are compared
by exact F2 linear algebra against B^2 = image of the coboundary on
C^1 = maps V4 -> K_1.

Part B: the chain-complex witness
---------------------------------
H_X is the 3 x 3 triangle incidence matrix [[1,1,0],[1,0,1],[0,1,1]].  For
theta_m = 2^(m-1) * (1,1,1) one checks H_X theta_m = 0 mod 2^m, and the
Bockstein value (1/2^m) H_X theta_m mod 2 is (1,1,1), which is not in the
F2 span of the columns of H_X mod 2.

All arithmetic is exact integer / F2 arithmetic.  Output is ASCII only.
"""

import sys

# ---------------------------------------------------------------------------
# group
# ---------------------------------------------------------------------------

ELEMENTS = [0, 1, 2, 3]
NAME = {0: "1", 1: "P", 2: "s", 3: "sP"}


def mul(g, h):
    return g ^ h


def mat_p(n):
    return ((1 % n, 1 % n), (0, (-1) % n))


def mat_id(n):
    return ((1 % n, 0), (0, 1 % n))


def action_matrix(g, n):
    """P and sP act by the signed-unipotent matrix; 1 and s act trivially."""
    return mat_p(n) if g in (1, 3) else mat_id(n)


def apply_mat(mat, v, n):
    return ((mat[0][0] * v[0] + mat[0][1] * v[1]) % n,
            (mat[1][0] * v[0] + mat[1][1] * v[1]) % n)


def act(g, v, n):
    return apply_mat(action_matrix(g, n), v, n)


def vadd(u, v, n):
    return ((u[0] + v[0]) % n, (u[1] + v[1]) % n)


def vsub(u, v, n):
    return ((u[0] - v[0]) % n, (u[1] - v[1]) % n)


def matmul(a, b, n):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) % n
                       for j in range(2)) for i in range(2))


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
# K_1-valued cochains (K_1 = (F2)^2 with the unipotent action of P)
# ---------------------------------------------------------------------------

def k1_act(g, v):
    a, b = v
    if g in (1, 3):
        return ((a ^ b) & 1, b & 1)
    return (a & 1, b & 1)


def k1_add(u, v):
    return (u[0] ^ v[0], u[1] ^ v[1])


def i1(g, c):
    return g * 2 + c


def i2(g, h, c):
    return (g * 4 + h) * 2 + c


def i3(g, h, k, c):
    return ((g * 4 + h) * 4 + k) * 2 + c


def pack2_k1(func):
    out = 0
    for g in ELEMENTS:
        for h in ELEMENTS:
            v = func(g, h)
            for c in (0, 1):
                if v[c] & 1:
                    out |= 1 << i2(g, h, c)
    return out


def unpack1_k1(bits):
    return {g: ((bits >> i1(g, 0)) & 1, (bits >> i1(g, 1)) & 1)
            for g in ELEMENTS}


def unpack2_k1(bits):
    return {(g, h): ((bits >> i2(g, h, 0)) & 1, (bits >> i2(g, h, 1)) & 1)
            for g in ELEMENTS for h in ELEMENTS}


def delta1_k1(bits):
    f = unpack1_k1(bits)
    return pack2_k1(lambda g, h: k1_add(k1_add(k1_act(g, f[h]),
                                               f[mul(g, h)]), f[g]))


def delta2_k1(bits):
    c = unpack2_k1(bits)
    out = 0
    for g in ELEMENTS:
        for h in ELEMENTS:
            for k in ELEMENTS:
                v = k1_add(k1_add(k1_act(g, c[(h, k)]), c[(mul(g, h), k)]),
                           k1_add(c[(g, mul(h, k))], c[(g, h)]))
                for comp in (0, 1):
                    if v[comp] & 1:
                        out |= 1 << i3(g, h, k, comp)
    return out


B2_BASIS_K1 = f2_basis([delta1_k1(1 << j) for j in range(8)])


def k1_nonzero_cells(bits):
    d = unpack2_k1(bits)
    return [(NAME[g], NAME[h], d[(g, h)])
            for g in ELEMENTS for h in ELEMENTS if d[(g, h)] != (0, 0)]


# ---------------------------------------------------------------------------
# cocycles with values in K_m
# ---------------------------------------------------------------------------

def is_cocycle(f, n):
    for g in ELEMENTS:
        for h in ELEMENTS:
            if f[mul(g, h)] != vadd(f[g], act(g, f[h], n), n):
                return False
    return True


def cocycle_from_generators(x, y, n):
    """Normalized cochain with f(P) = x, f(s) = y, f(sP) = f(P) + P . f(s)."""
    return ((0, 0), x, y, vadd(x, act(1, y, n), n))


def enumerate_z1(m):
    """Enumerate Z^1(V4;K_m) exactly.

    A normalized crossed homomorphism is determined by f(P) and f(s).  Two
    necessary conditions come from P*P = 1 and s*s = 1:

        f(P) + P . f(P) = 0,      f(s) + s . f(s) = 0.

    All elements of K_m are screened against these, and every surviving pair
    is then verified on all 16 pairs of group elements, so nothing is missed.
    """
    n = 1 << m
    module = [(a, b) for a in range(n) for b in range(n)]
    x_cand = [x for x in module if vadd(x, act(1, x, n), n) == (0, 0)]
    y_cand = [y for y in module if vadd(y, act(2, y, n), n) == (0, 0)]
    out = []
    for x in x_cand:
        for y in y_cand:
            f = cocycle_from_generators(x, y, n)
            if is_cocycle(f, n):
                out.append(f)
    return out


def enumerate_b1(m):
    n = 1 << m
    module = [(a, b) for a in range(n) for b in range(n)]
    return {tuple(vsub(act(g, c, n), c, n) for g in ELEMENTS) for c in module}


def add_cocycles(f1, f2, n):
    return tuple(vadd(u, v, n) for u, v in zip(f1, f2))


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
    print("-" * 72)
    print(title)
    print("-" * 72)


LEVELS = {}


# ---------------------------------------------------------------------------
# Part A, section 1: the module and its cohomology
# ---------------------------------------------------------------------------

def section_module():
    rule("Part A, Section 1. The module K_m = (Z/2^m)^2 and its action")
    print("  P acts by [[1, 1], [0, -1]] mod 2^m; s acts by the identity.")
    print("")
    print("   m | matrix of P       | P^2 = I | s^2 = I | P s = s P")
    print("  ---+-------------------+---------+---------+----------")
    ok = True
    for m in range(1, 7):
        n = 1 << m
        p = mat_p(n)
        e = mat_id(n)
        sq = matmul(p, p, n) == e
        comm = matmul(p, e, n) == matmul(e, p, n)
        label = "[[%d, %d], [%d, %d]]" % (p[0][0], p[0][1], p[1][0], p[1][1])
        print("  %2d | %-17s | %-7s | %-7s | %s"
              % (m, label, "yes" if sq else "no", "yes",
                 "yes" if comm else "no"))
        ok = ok and sq and comm
    print("")
    check("P^2 = I, s^2 = I and P s = s P for m = 1..6", ok)
    n = 2
    check("at m = 1 the matrix of P is the unipotent [[1, 1], [0, 1]]",
          mat_p(n) == ((1, 1), (0, 1)))


def section_cohomology():
    rule("Part A, Section 2. H^1(V4;K_m) for m = 1..6")
    print("   m | modulus | |Z^1| | |B^1| | |H^1| | generator f(s)")
    print("  ---+---------+-------+-------+-------+---------------")
    ok_z = ok_b = ok_h = ok_gen = True
    for m in range(1, 7):
        n = 1 << m
        z1 = enumerate_z1(m)
        b1 = enumerate_b1(m)
        classes = []
        seen = set()
        for f in z1:
            if f in seen:
                continue
            coset = frozenset(add_cocycles(f, b, n) for b in b1)
            classes.append(f)
            seen |= coset
        LEVELS[m] = {"z1": z1, "b1": b1, "classes": classes}
        q = 1 << (m - 1)
        gen = cocycle_from_generators((0, 0), (q, 0), n)
        gen_ok = gen in set(z1) and gen not in b1
        print("  %2d | %7d | %5d | %5d | %5d | (%d, 0)"
              % (m, n, len(z1), len(b1), len(classes), q))
        ok_z = ok_z and len(z1) == (1 << (m + 1))
        ok_b = ok_b and len(b1) == (1 << m)
        ok_h = ok_h and len(classes) == 2
        ok_gen = ok_gen and gen_ok
    print("")
    check("|Z^1(V4;K_m)| = 2^(m+1) for m = 1..6", ok_z)
    check("|B^1(V4;K_m)| = 2^m for m = 1..6", ok_b)
    check("|H^1(V4;K_m)| = 2 for m = 1..6", ok_h)
    check("the class with f(P) = 0, f(s) = (2^(m-1), 0) generates H^1",
          ok_gen)


def class_of(f, m):
    n = 1 << m
    return frozenset(add_cocycles(f, b, n) for b in LEVELS[m]["b1"])


# ---------------------------------------------------------------------------
# Part A, section 3: connecting maps
# ---------------------------------------------------------------------------

def connecting(f, m):
    """delta_m applied to a level-m 1-cocycle f.

    The integer representatives of f are reused as a cochain with values in
    K_(m+1); the twisted coboundary is taken there, checked to be divisible
    by 2^m, and divided down into K_1 = (F2)^2.
    """
    n2 = 1 << (m + 1)
    div = 1 << m
    lift = [tuple(v) for v in f]
    raw = {}
    for g in ELEMENTS:
        for h in ELEMENTS:
            raw[(g, h)] = vadd(vsub(act(g, lift[h], n2),
                                    lift[mul(g, h)], n2), lift[g], n2)
    divisible = all(v[0] % div == 0 and v[1] % div == 0 for v in raw.values())
    bits = pack2_k1(lambda g, h: ((raw[(g, h)][0] // div) % 2,
                                  (raw[(g, h)][1] // div) % 2))
    return divisible, bits


def section_connecting():
    rule("Part A, Section 3. Connecting map for 0 -> K_1 -> K_(m+1) -> K_m -> 0")
    dim_b2 = len(B2_BASIS_K1)
    rank_d2 = len(f2_basis([delta2_k1(1 << j) for j in range(32)]))
    dim_z2 = 32 - rank_d2
    print("  full inhomogeneous bar complex over F2 (cochains not normalized):")
    print("  dim C^2 = 32, dim Z^2 = %d, dim B^2 = %d, dim H^2(V4;K_1) = %d"
          % (dim_z2, dim_b2, dim_z2 - dim_b2))
    check("dim H^2(V4;K_1) = 1, so its nonzero class is unique",
          dim_z2 - dim_b2 == 1)
    print("")
    print("   m | delta_m(generator) | divisible by 2^m | kernel of delta_m")
    print("  ---+--------------------+------------------+------------------")
    ok_nonzero = ok_div = ok_kernel = ok_welldef = ok_cocycle = True
    cells = None
    for m in range(1, 6):
        n = 1 << m
        q = 1 << (m - 1)
        gen = cocycle_from_generators((0, 0), (q, 0), n)
        div, bits = connecting(gen, m)
        nonzero = not f2_in_span(bits, B2_BASIS_K1)
        ok_div = ok_div and div
        ok_nonzero = ok_nonzero and nonzero
        ok_cocycle = ok_cocycle and delta2_k1(bits) == 0
        # well-definedness: every cocycle in a class gives the same H^2 class
        gen_class = class_of(gen, m)
        for f in gen_class:
            _, other = connecting(f, m)
            if not f2_in_span(bits ^ other, B2_BASIS_K1):
                ok_welldef = False
        kernel_size = 0
        for rep in LEVELS[m]["classes"]:
            _, b = connecting(rep, m)
            if f2_in_span(b, B2_BASIS_K1):
                kernel_size += 1
        ok_kernel = ok_kernel and kernel_size == 1
        if cells is None:
            cells = k1_nonzero_cells(bits)
        elif cells != k1_nonzero_cells(bits):
            cells = [("VARIES", "", ())]
        print("  %2d | %-18s | %-16s | %s"
              % (m, "nonzero" if nonzero else "ZERO",
                 "yes" if div else "no",
                 "0 (trivial)" if kernel_size == 1 else "nontrivial"))
    print("")
    print("  nonzero cells of the representative of delta_m(generator),")
    print("  written in the basis (first coordinate, second coordinate):")
    for g, h, v in cells:
        print("    (%-2s, %-2s) -> (%d, %d)" % (g, h, v[0], v[1]))
    check("the lifted coboundary is divisible by 2^m at every rung", ok_div)
    check("each connecting cochain is a 2-cocycle", ok_cocycle)
    check("delta_m is well defined on cohomology classes", ok_welldef)
    check("delta_m(generator) is nonzero in H^2(V4;K_1) for m = 1..5",
          ok_nonzero)
    check("ker(delta_m) = 0 for m = 1..5", ok_kernel)


def section_exactness():
    rule("Part A, Section 4. Reduction image versus kernel of the connecting map")
    print("   m | image of H^1(K_(m+1)) -> H^1(K_m) | ker(delta_m) | equal")
    print("  ---+-----------------------------------+--------------+------")
    ok = True
    for m in range(1, 6):
        n = 1 << m
        zero_class = class_of(cocycle_from_generators((0, 0), (0, 0), n), m)
        image = set()
        for rep in LEVELS[m + 1]["classes"]:
            reduced = tuple((v[0] % n, v[1] % n) for v in rep)
            image.add(class_of(reduced, m))
        kernel = set()
        for rep in LEVELS[m]["classes"]:
            _, b = connecting(rep, m)
            if f2_in_span(b, B2_BASIS_K1):
                kernel.add(class_of(rep, m))
        same = image == kernel
        ok = ok and same and image == {zero_class}
        print("  %2d | %-33s | %-12s | %s"
              % (m,
                 "0 only" if image == {zero_class} else "%d classes" % len(image),
                 "0 only" if kernel == {zero_class} else
                 "%d classes" % len(kernel),
                 "yes" if same else "no"))
    print("")
    check("image of the reduction equals ker(delta_m) = 0 for m = 1..5", ok)
    print("")
    print("  Split:")
    print("    levelwise value  : each level m has a nonzero H^1 class whose")
    print("                       connecting obstruction delta_m is nonzero.")
    print("    persistent class : impossible, because a reduction-compatible")
    print("                       class must lie in ker(delta_m), which is 0.")
    check("a nonzero reduction-persistent class cannot exist in this tower",
          ok)


# ---------------------------------------------------------------------------
# Part B: chain-complex Bockstein witness
# ---------------------------------------------------------------------------

H_X = ((1, 1, 0), (1, 0, 1), (0, 1, 1))


def matvec(mat, v, modulus=None):
    out = []
    for row in mat:
        val = sum(a * b for a, b in zip(row, v))
        out.append(val % modulus if modulus else val)
    return tuple(out)


def section_css():
    rule("Part B. Chain-complex Bockstein witness")
    print("  H_X = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]")
    print("")
    print("   m | theta_m            | H_X theta_m        | mod 2^m | beta_m")
    print("  ---+--------------------+--------------------+---------+--------")
    ok_cycle = ok_beta = True
    for m in range(1, 7):
        n = 1 << m
        q = 1 << (m - 1)
        theta = (q, q, q)
        prod = matvec(H_X, theta)
        is_cycle = all(v % n == 0 for v in prod)
        beta = tuple((v // n) % 2 for v in prod)
        ok_cycle = ok_cycle and is_cycle
        ok_beta = ok_beta and beta == (1, 1, 1)
        print("  %2d | %-18s | %-18s | %-7s | %s"
              % (m, str(theta), str(prod), "zero" if is_cycle else "NONZERO",
                 str(beta)))
    print("")
    check("H_X theta_m = 0 mod 2^m for m = 1..6, so theta_m is a cycle",
          ok_cycle)
    check("beta_m([theta_m]) = (1/2^m) H_X theta_m mod 2 = (1, 1, 1)",
          ok_beta)

    columns = [tuple(H_X[r][c] % 2 for r in range(3)) for c in range(3)]
    col_bits = [sum(v[i] << i for i in range(3)) for v in columns]
    basis = f2_basis(col_bits)
    target = 0b111
    parities = [sum(v) % 2 for v in columns]
    print("")
    print("  columns of H_X mod 2: " + ", ".join(str(v) for v in columns))
    print("  rank of the column span over F2: %d" % len(basis))
    print("  parity of each column: " + ", ".join(str(p) for p in parities))
    check("every column of H_X mod 2 has even parity", all(p == 0 for p in
                                                           parities))
    check("the column span over F2 is the even-parity plane (rank 2)",
          len(basis) == 2)
    check("(1, 1, 1) has odd parity and is not in the F2 column span",
          not f2_in_span(target, basis))
    check("beta_m([theta_m]) is a nonzero class for m = 1..6",
          ok_beta and not f2_in_span(target, basis))


def main():
    print("=" * 72)
    print("REPLAY 3 -- SIGNED-UNIPOTENT COEFFICIENT TOWER AND CHAIN WITNESS")
    print("Klein four-group V4 = {1, P, s, sP}; exact integer / F2 arithmetic")
    print("=" * 72)
    section_module()
    section_cohomology()
    section_connecting()
    section_exactness()
    section_css()
    print("")
    print("=" * 72)
    if FAILURES:
        print("VERDICT: %d CHECK(S) FAILED" % len(FAILURES))
        for label in FAILURES:
            print("  failed: " + label)
        print("=" * 72)
        return 1
    print("VERDICT: ALL PASS")
    print("=" * 72)
    return 0


if __name__ == "__main__":
    sys.exit(main())
