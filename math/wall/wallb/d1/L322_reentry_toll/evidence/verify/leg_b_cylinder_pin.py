#!/usr/bin/env python3
"""L322 attack leg B (original design): the TL2 pin derived WITHOUT
consuming L261's prefix rigidity.

Design: TL2's whole arithmetic rests on "prefix rigidity pins
x_0 == -a b^(-1) mod 2^(mN+1)". This leg re-derives that pin from
first principles with a bit-lift cylinder solver: the first n parity
letters of a T-orbit depend on x_0 mod 2^n only, and flipping bit j
of x_0 flips exactly letter j (adding 2^j adds the odd number 3^{k_j}
to x_j and disturbs no earlier letter) -- so the class mod 2^n
reading any word is UNIQUE and constructible bit by bit. The solver
never touches cores, congruences, or modular inverses; agreement with
the -a b^(-1) formula is then a genuine two-route derivation of the
pin, and the deep rungs get DIRECT letter verification the committed
evidence only performs at m = 2.

What this checks (exit 0 iff all pass):
  1. Solver soundness: on 300 random words (lengths 1..24) the
     solved class representative reads the word, and a sampling of
     in-class members read it too while bit-perturbed members fail
     at exactly the perturbed letter's index or later.
  2. THE PIN, two routes: for m = 1..4 at (19, 30), the bit-lift
     class of (u(19))^m || 0 (length mN + 1) equals
     -a b^(-1) mod 2^(mN+1), and its least positive member equals
     the page rung r_m.
  3. Direct deep-rung letter audit: r_3 reads (u(19))^3 || 0 (91
     letters) and r_4 reads (u(19))^4 || 0 (121 letters) on the
     actual orbit -- beyond the evidence's m = 2 audit.
  4. BR0 price at every tight cell: the bit-lift class of u(O) || 0
     has least member 2^(N+1) - 28 for every odd O in 19..29 --
     TL2's m = 1 consistency row derived without the congruence.
  5. O = 3 exhaustive brute: {x < 2^13 reading (u(3))^2 || 0} is
     exactly {2660} (full enumeration, cell-agnostic machinery).
  6. Mutation sensitivity: flipping one interior letter of the m = 2
     target word moves the solved class (and the moved class's least
     member no longer reads the original word) -- the solver cannot
     rubber-stamp.

Runtime ~5 s. Deterministic (seeded), stdlib only.
"""

import random
import sys

# ---------------------------------------------------------------- map

def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def letters(x, n):
    out = []
    for _ in range(n):
        out.append(x & 1)
        x = T(x)
    return out


def cylinder(word):
    """the unique r in [0, 2^n) whose class mod 2^n reads word;
    built bit by bit -- flipping bit j flips exactly letter j."""
    r = 0
    for j, want in enumerate(word):
        if letters(r, j + 1)[j] != want:
            r += 1 << j
    return r


def u_word(o):
    return [0, 0, 1] + [0, 1, 1] * ((o - 1) // 2)


def main():
    failures = 0

    def check(label, ok):
        nonlocal failures
        print(('PASS' if ok else 'FAIL'), label)
        if not ok:
            failures += 1

    rng = random.Random(3221)

    # 1. solver soundness on random words
    ok_read = ok_members = ok_perturb = True
    for _ in range(300):
        n = rng.randint(1, 24)
        w = [rng.randint(0, 1) for _ in range(n)]
        r = cylinder(w)
        ok_read &= letters(r, n) == w
        member = r + rng.randint(1, 50) * (1 << n)
        ok_members &= letters(member, n) == w
        j = rng.randrange(n)
        bad = member + (1 << j)
        got = letters(bad, n)
        ok_perturb &= got != w and got[:j] == w[:j] and got[j] != w[j]
    check('solver soundness: 300 random words -- representative and '
          'in-class members read the word', ok_read and ok_members)
    check('perturbation: adding 2^j flips exactly letter j (earlier '
          'letters intact) on all 300 samples', ok_perturb)

    # 2. the pin, two routes, m = 1..4 at (19, 30)
    o, n = 19, 30
    a, b = 21805902836, 88519643
    page_rungs = [2147483620, 1352969444040638436,
                  2288172341768721888184369124,
                  2609089237756255878737628047870001124]
    u19 = u_word(o)
    ok_pin = ok_least = True
    classes = []
    for m in range(1, 5):
        depth = m * n + 1
        target = u19 * m + [0]
        assert len(target) == depth
        cls = cylinder(target)
        classes.append(cls)
        formula = (-a * pow(b, -1, 1 << depth)) % (1 << depth)
        ok_pin &= cls == formula
        least = cls if cls > 0 else (1 << depth)
        ok_least &= least == page_rungs[m - 1]
    check('THE PIN two-route: bit-lift class of (u(19))^m || 0 == '
          '-a b^(-1) mod 2^(mN+1) for m = 1..4 (prefix rigidity '
          're-derived without L261)', ok_pin)
    check('least positive member of each class == page rung r_m, '
          'm = 1..4', ok_least)

    # 3. direct deep-rung letter audit
    check('r_3 reads (u(19))^3 || 0 -- 91 letters on the actual '
          'orbit', letters(page_rungs[2], 3 * n + 1) == u19 * 3 + [0])
    check('r_4 reads (u(19))^4 || 0 -- 121 letters on the actual '
          'orbit', letters(page_rungs[3], 4 * n + 1) == u19 * 4 + [0])

    # 4. BR0 price at every tight cell, congruence-free
    ok = True
    for oo in range(19, 30, 2):
        nn = (3 * oo + 3) // 2
        cls = cylinder(u_word(oo) + [0])
        least = cls if cls > 0 else (1 << (nn + 1))
        ok &= least == (1 << (nn + 1)) - 28
    check('BR0 price: bit-lift least member of [u(O) || 0] == '
          '2^(N+1) - 28 at every tight O in 19..29', ok)

    # 5. O = 3 exhaustive brute
    t3 = u_word(3) * 2 + [0]
    hits = [x for x in range(1, 1 << 13) if letters(x, 13) == t3]
    check('O = 3 brute: {x < 2^13 reading (u(3))^2 || 0} == {2660} '
          '(exhaustive)', hits == [2660])

    # 6. mutation sensitivity
    m2 = u19 * 2 + [0]
    mut = list(m2)
    mut[17] ^= 1
    cls_orig, cls_mut = cylinder(m2), cylinder(mut)
    moved = cls_orig != cls_mut
    least_mut = cls_mut if cls_mut > 0 else (1 << len(mut))
    check('mutation: flipping letter 17 of the m = 2 word moves the '
          'class, and the moved class reads the MUTATED word, not '
          'the original', moved
          and letters(least_mut, len(mut)) == mut != m2)

    print('leg B verdict:',
          'PIN INDEPENDENTLY DERIVED' if failures == 0
          else '%d failed' % failures)
    return 0 if failures == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
