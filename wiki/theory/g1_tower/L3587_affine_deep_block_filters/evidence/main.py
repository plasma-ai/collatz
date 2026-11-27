"""Exact retained finite evidence. No infinite H1 source is constructed."""

from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(value, label):
    if not CHECKER.check(label, bool(value)):
        raise AssertionError(label)


def affine_candidates():
    """Solve the two-depth equation, then test every depth 2..30 exactly."""
    r = F(2, 3)
    rows = []
    for k2 in range(3):
        for k3 in range(4):
            B = (r**k2-r**k3)/(r**2-r**3)
            A = r**k2-B*r**2
            a, b = 2*A+B, -A
            if a <= 0:
                continue
            matches = []
            for d in range(2, 31):
                ks = [k for k in range(d+1) if r**k == A+B*r**d]
                if not ks:
                    break
                matches.append(ks[0])
            if len(matches) != 29:
                continue
            check(all(r**k == -b+(a+2*b)*r**d
                      for d, k in zip(range(2, 31), matches, strict=True)),
                  'the retained parameters satisfy the y-coordinate identity')
            fixed = len(set(matches)) == 1
            distance = len({d-k for d, k in zip(range(2, 31), matches)}) == 1
            check(fixed or distance, 'all surviving affine maps are clock shifts')
            rows.append({'a': str(a), 'b': str(b), 'kind': 'fixed k' if fixed else 'fixed d-k',
                         'value': matches[0] if fixed else 2-matches[0], 'contracting': a<1})
    for k in range(2, 9):
        for u in (1, 5, 11):
            n = (3**k*u-1)//2
            z = 2**k*u-1
            check(F(z) == 2*r**k*n+r**k-1 and z<n, 'guarded contracting source')
            x = z
            for _ in range(k):
                check(x%2 == 1, 'inverse clock odd step')
                x = (3*x+1)//2
            check(x == 2*n and x//2 == n, 'contraction coalesces in k+1 steps')
    return rows


def paired_affine_candidates():
    """A repair: allow both even letters of two deep blocks to move freely."""
    r = F(2, 3)
    pairs = ((2, 3), (3, 4), (4, 5), (5, 7), (7, 10), (10, 15), (15, 21))
    data = []
    for d, e in pairs:
        S = d+e
        outputs = {r**u+2*r**v: (u, v) for u in range(S+1) for v in range(u, S+1)}
        data.append((r**d+2*r**S, 4*r**S-1, outputs))
    x0, y0, out0 = data[0]
    x1, y1, out1 = data[1]
    det = x0*y1-x1*y0
    found = set()
    for z0 in out0:
        for z1 in out1:
            a = (z0*y1-z1*y0)/det
            b = (x0*z1-x1*z0)/det
            if not 0<a<1:
                continue
            if all(a*x+b*y in outputs for x, y, outputs in data):
                found.add((a, b))
    rows = []
    for a, b in sorted(found):
        ks = [k for k in range(2, 20) if a == 2*r**k and b == -r**k]
        check(len(ks) == 1, 'two-even repair still contracts only by clock shift')
        rows.append({'y_slope': str(a), 'y_offset': str(b), 'inverse_clock_k': ks[0]})
    check(len(rows) == 2, 'both admissible inverse-clock contractions retained')
    return rows


def bounded_offset_repair():
    """Finite first test for a fixed slope with a state-dependent offset."""
    rows = []
    r = F(2, 3)
    for a, Q in ((F(17, 32), 64), (F(23, 32), 64), (F(8, 9), 18)):
        states = {F(j, Q) for j in range(-2*Q, 2*Q+1)}
        counts = []
        for d in (20, 21, 22):
            next_states = set()
            for b in states:
                for k in range(d+1):
                    bnext = (b+r**k)/(2*r**d)-a/2
                    if -2<=bnext<=2 and (bnext*Q).denominator == 1:
                        next_states.add(bnext)
            states = next_states
            counts.append(len(states))
            if d == 21 and a != F(8, 9):
                check(not states, 'nonclock slopes already have no state after depths twenty and twenty-one')
        if a == F(8, 9):
            check(states == {F(-4, 9)}, 'inverse-clock finite-offset state persists')
        else:
            check(not states, 'H2 slope finite-offset repair has no surviving state')
        rows.append({'slope': str(a), 'denominator': Q, 'offset_bound': 2,
                     'depths': [20, 21, 22], 'surviving_state_counts': counts,
                     'final_states': [str(b) for b in sorted(states)]})
    return rows


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    affine_candidates()
    paired_affine_candidates()
    bounded_offset_repair()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
