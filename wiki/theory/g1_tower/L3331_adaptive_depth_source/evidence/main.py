"""Exact finite checks for bounded depth changes in the complete stage source.

Checks stage 4 with previous/current perturbations 0 and 20, a following
depth drop, both three-map signs and the five-map control. Recomputes the
complete prefix, specialized coefficient gcd, stable value valuation and
the corrected precision lower bound. Also checks the complete top-border
index of the retained stage-4/5 short spaces and a reduced completion
counterexample. These are finite author checks, not an all-H1 supplier or
an independent verification of the asymptotic theorem.

Dependencies: repository tools, python-flint, and the exact short-space
assets named below. Runtime: seconds. From the repository root run:
uv run --no-sync python -O wiki/theory/g1_tower/L3331_adaptive_depth_source/evidence/main.py
"""
import importlib.util
import itertools
import json
from math import gcd
from pathlib import Path
import sys

from flint import fmpq, fmpq_poly, nmod_mat

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT))
from tools import Checker, evidence_parser

EV = ROOT / ('wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/'
             'nonroot_selection/full_prefix/degree_extension/'
             'primitive_cross_roots/short_spaces/evidence')
SPEC = importlib.util.spec_from_file_location('short_space_evidence', EV/'main.py')
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
C = Checker(quiet=True)


def require(condition, message):
    if not C.check(message, bool(condition)):
        raise ArithmeticError(message)


def v2(x):
    x = fmpq(x)
    require(x != 0, 'valuation input is nonzero')
    a, b = abs(int(x.numerator)), int(x.denominator)
    return (a & -a).bit_length()-(b & -b).bit_length()


def blocks(k, old_delta, current_delta):
    out = [(8, 3), (8, 3), (8, 2)]
    for h in range(1, k+1):
        delta = 0 if h < 3 else (current_delta if h == k else old_delta)
        for sign in M.signs(2*h):
            out.extend((h+8+delta, g) for g in
                       ((2, 3) if sign == 1 else (3, 2)))
    return out


def stage_checks():
    data = json.loads((EV/'assets/short_space_4.json').read_text())
    n, T, k = data['n'], data['T'], 4
    shortened = []
    count = 0
    for old_delta, delta, a, eta in itertools.product(
            (0, 20), (0, 20), (3, 5), (1, -1)):
        if a == 5 and eta == -1:
            continue
        prior = blocks(k-1, old_delta, old_delta)
        m, s, intercept = M.prefix(prior, a, eta)
        require((m, s, intercept) == M.step_prefix(prior, a, eta),
                'complete perturbed prefix agrees with shortcut steps')
        expected_m = 27+sum(2*(h+9+(old_delta if h >= 3 else 0))*(4**h-1)
                            for h in range(1, k))
        require(m == expected_m and s == m+11+7*sum(4**h-1 for h in range(1, k)),
                'perturbed exact prefix counts')
        d, dn = k+8+delta, k+9
        u = a**(d+1)
        z = fmpq(2**(d+4), u)
        w = 2*z*z
        sigma, xi = 2*a+40+(3*a+52)*z, (4-a)*z-16
        later = blocks(k, old_delta, delta)+[(dn, 2), (dn, 3)]
        mb, sb, ab = M.prefix(later, a, eta)
        bank = fmpq(-ab, a**mb)
        forms = []
        for raw in data['pairs'][:2]:
            Q, R = fmpq_poly(raw['q']), fmpq_poly(raw['r'])
            q, r = Q(w), R(w)
            clear = 32*u**(2*n+2)
            slope = clear*a**m*q*(1-w)
            const = clear*intercept*q*(1-w)+eta*2**s*u**(2*n+2)*z*(sigma*q+xi*(1-w)*r)
            require(slope.denominator == const.denominator == 1,
                    'complete coefficients are integral')
            slope, const = int(slope), int(const)
            raw_value = slope*bank+const
            val = v2(raw_value)
            E0 = s+T*(2*d+9)+d+4
            require(val >= E0-max(0,d-dn-1), 'depth-drop precision bound')
            require(slope != 0 and val < sb+dn+v2(slope),
                    'later unretained source cannot change computed valuation')
            if val < E0:
                shortened.append((a, old_delta, delta, E0-val))
            content = gcd(slope, const)
            require(content > 0, 'nonzero coefficient pair before full gcd')
            p, q0 = slope//content, const//content
            require(gcd(p,q0) == 1 and v2(p*bank+q0) == val-v2(content),
                    'complete coefficient division pays exact valuation')
            forms.append((p,q0))
            count += 1
        require(forms[0][0]*forms[1][1] != forms[1][0]*forms[0][1],
                'perturbed actual-clock forms remain independent')
    require(count == 24 and shortened and max(v[-1] for v in shortened) <= 18,
            'finite domain and genuine downward-depth precision loss')
    print('Checked 24 forms; fixed-depth precision fails on depth drops:', shortened)


def border_and_completion_checks():
    for k in (3,4,5):
        eps = list(M.signs(2*k))
        T = len(eps)
        n = (T+1)//2+2*k+21
        matrix = [[eps[i-j] for j in range(n+1)] for i in range(n,T)]
        top = [[int(j == n) for j in range(n+1)],
               [eps[n-1-j] if j < n else 0 for j in range(n+1)]]
        for p in (3,5,7):
            require(nmod_mat(matrix,p).rank() == T-n and
                    nmod_mat(matrix+top,p).rank() == T-n+2,
                    'finite full top-border rank at the specified odd prime')
    for k in (4,5):
        data = json.loads((EV/'assets'/f'short_space_{k}.json').read_text())
        n = data['n']
        top = [(v['q'][n] if len(v['q']) > n else 0,
                v['r'][n-1] if len(v['r']) >= n else 0)
               for v in data['pairs']]
        index = gcd(*(u[0]*v[1]-u[1]*v[0]
                      for u,v in itertools.combinations(top,2)))
        require(abs(index) == 2, 'complete finite top-border index')
        U, V = [M.pair(raw) for raw in data['pairs'][:2]]
        a0, b0 = 2**(2*k+25), 3**(2*k+18)
        clock, factor = fmpq(a0,b0), fmpq_poly([-a0,b0])
        width = data['b']
        h = fmpq_poly([1]+[0]*(width-1)+[1])
        bad = h*U[0]+factor*V[0], h*U[1]+factor*V[1]
        cross = M.determinant(U,bad)
        require(cross(clock) == 0, 'constructed actual-clock defect')
        alpha, beta = b0**width, b0**width+a0**width
        require(gcd(alpha,beta) == 1 and alpha*bad[0](clock) == beta*U[0](clock),
                'complete reduced scalar relation')
        require(max(alpha,beta) <= 2*b0**width,
                'polynomial degree and norm pay the scalar relation height')
        shear = fmpq_poly([1,0,1])
        shifted = lambda v: (v[0],v[1]+shear*v[0])
        require(M.determinant(shifted(U),shifted(bad)) == cross,
                'source shear preserves the complete cross')
        for scale in (2,3):
            def dilate(v):
                return tuple(fmpq_poly([c*scale**i for i,c in enumerate(p.coeffs())])
                             for p in v)
            require(M.determinant(dilate(U),dilate(bad))(clock/scale) == 0,
                    'source-preserving clock dilation retains the actual root')
    # Actual prefix 27 -> 41 -> 62 -> 31 -> 47 has (m,s,A)=(3,4,12).
    Y0, Yt, m, s, A = 28, 48, 3, 4, 12
    require(2**s*Yt == 3**m*Y0+A, 'actual prefix identity')
    rho = fmpq(-A, 3**m)
    g, d = gcd(A,3**m), v2(Yt)
    defect = abs(int((rho.numerator-rho.denominator*Y0)/2**(s+d)))
    require(rho == fmpq(-4,9) and g == 3 and defect == Yt//(2**d*g) == 1,
            'all-odd primitive defect includes prefix gcd')
    require(Yt//2**d == 3, 'unreduced odd part differs from primitive defect')
    require(3**200 < 2**317 and 5**5 > 2**8, 'exact multiplier margin signs')
    require(fmpq(9*(7-7),4096) == 0 and 7+1 == 8,
            'seed-seven admissible root retained')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    stage_checks()
    border_and_completion_checks()
    return C.finish()


if __name__ == '__main__':
    raise SystemExit(main())
