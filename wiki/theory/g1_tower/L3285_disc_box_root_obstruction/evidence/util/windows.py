"""Exact disc-box and overlapping-window diagnostics; no asymptotic inference."""
import json
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import comb, gcd
from pathlib import Path

from flint import fmpz_mat, fmpz_poly
from tools import Checker

ROOT = next(parent for parent in Path(__file__).resolve().parents if (parent / "pyproject.toml").is_file())
spec = spec_from_file_location('product_supply', ROOT / 'wiki/theory/g1_tower/L3284_nonperiodic_padded_product_supply/evidence/main.py')
C = module_from_spec(spec)
spec.loader.exec_module(C)
check = Checker(quiet=True)


def ck(name, condition):
    if not check.check(name, bool(condition)):
        raise ArithmeticError(name)


def vfrac(q):
    return C.v2(q.numerator)-C.v2(q.denominator)


def disc_tests():
    # Full basis, not only sampled vectors; direct integer reconstruction.
    for n, V, U, N in [(1, 0, 3, 1), (3, 17, 4, 1), (5, 31, 7, 37), (4, 0, 2, 3)]:
        x = fmpz_poly([-N, 1])
        rows = []
        for k in range(n+1):
            p = (1 << max(0, V-k*U))*x**k
            row = [int(p[j]) for j in range(n+1)]
            rows.append(row)
            for center in (Fraction(N), Fraction(N)+Fraction(1 << U, 3), Fraction(N)+(1 << U)*7):
                for j in range(n+1):
                    jet = C.hasse(row, center, j)
                    ck('disc basis membership', not jet or vfrac(jet) >= max(0, V-j*U))
        ck('disc basis exact determinant', abs(int(fmpz_mat(rows).det())) == 1 << sum(max(0,V-k*U) for k in range(n+1)))
    # Large residues need not imply squarefree escape: rational nonintegral bank.
    # At -1/3, clear each derivative by 3^(n-j). A nonzero value then needs
    # ||Q|| >= 2^V/3^n, and a nonzero first derivative needs >=2^(V-U)/(n*3^(n-1)).
    n, V, U = 4, 600, 200
    rho = Fraction(-1, 3)
    N = -pow(3, -1, 1 << U) % (1 << U)
    ck('rational contrast residue is large', N.bit_length() >= U-1)
    p = (1 << (V-2*U))*fmpz_poly([1, 3])**2
    q = p*fmpz_poly([0, 1])
    for poly in (p,q):
        row = [int(poly[j]) for j in range(n+1)]
        ck('rational contrast short', sum(abs(c) for c in row)*(n*3**n) < 1 << (V-U))
        for k in range(n+1):
            jet = C.hasse(row, rho, k)
            ck('rational contrast jets', not jet or vfrac(jet) >= max(0,V-k*U))
    # Two discs with the same center can have different sublattice indices.
    ck('containment does not identify a sublattice', 2**(V*(n+1)) != 2**sum(max(0,V-k*U) for k in range(n+1)))
    witness = [1, -2, 1]
    ck('different integer discs distinguish membership',
       C.hasse(witness, 1, 0) == 0 and C.v2(C.hasse(witness, 3, 0)) < 10)
    print(json.dumps(dict(test='disc', checks='passed', rational_residue_bits=N.bit_length(), rational_double_factor=[1,6,9])), flush=True)


def reduce_window(n, m, data, bank):
    V, rows = C.products(n,m,data)
    U = data[-1][2]
    generators = fmpz_mat(rows+[[1 << V if j==i else 0 for j in range(n+1)] for i in range(n+1)])
    hermite, trans = generators.hnf(transform=True)
    ck('Hermite exact transform', trans*generators == hermite and abs(int(trans.det())) == 1)
    base = fmpz_mat([[int(hermite[i,j]) for j in range(n+1)] for i in range(hermite.nrows()) if any(hermite[i,j] for j in range(n+1))])
    reduced, trans = base.lll(transform=True)
    ck('reduction exact transform', trans*base == reduced and abs(int(trans.det())) == 1)
    allrows = sorted([[int(reduced[i,j]) for j in range(n+1)] for i in range(n+1)], key=lambda r: sum(map(abs,r)))
    N = bank % (1 << U)
    x = fmpz_poly([-N,1])
    for row in allrows:
        coefficients = [C.hasse(row,N,k) for k in range(n+1)]
        ck('integer Taylor reconstruction', sum((int(c)*x**k for k,c in enumerate(coefficients)), fmpz_poly(0)) == fmpz_poly(row))
        ck('every reduced row in disc box', all(not c or C.v2(c) >= max(0,V-k*U) for k,c in enumerate(coefficients)))
    short = allrows[:2]
    for row in short:
        ck('diagnostic first-jet margin', n*sum(map(abs,row)) < 1 << (V-U))
    common = fmpz_poly(short[0]).gcd(fmpz_poly(short[1]))
    details = []
    for row in short:
        content = gcd(*row)
        primitive = [c//content for c in row]
        details.append(dict(H=sum(map(abs,row)).bit_length(), primitive_H=sum(map(abs,primitive)).bit_length(), content_v2=C.v2(content), primitive_V=V-C.v2(content), value_at_bank_one=C.hasse(row,1,0)==0, derivative_at_bank_one=C.hasse(row,1,1)==0))
    return short, dict(V=V,U=U,N_bits=N.bit_length(),index_exponent=C.v2(int(base.det())),rows=details,gcd=[int(c) for c in common],gcd_degree=common.degree())


def run_windows(label, data, bank, cyclic=False):
    n,m=12,3
    union=[]
    common=None
    reports=[]
    # Same-bank affine transport includes every unselected step.
    for (a,b,t),(aa,bb,tt) in zip(data,data[1:]):
        ck('integer slope transport', aa%a==0)
        factor=aa//a
        ck('word multiplier transport', factor > 0 and factor%2==1)
        ck('integral toll transport', (bb-factor*b)%(1 << t)==0)
        toll=(bb-factor*b)//(1 << t)
        ck('transport identity', aa*bank+bb == factor*(a*bank+b)+(1 << t)*toll)
        ck('exact compatible valuations', C.v2(a*bank+b)==t and C.v2(aa*bank+bb)==tt)
    for offset in range(6):
        short, report=reduce_window(n,m,data[offset:offset+n+m-1],bank)
        union+=short
        for row in short:
            poly=fmpz_poly(row)
            common=poly if common is None else common.gcd(poly)
        report.update(offset=offset, union_rank=fmpz_mat(union).rank(),union_gcd_degree=common.degree())
        reports.append(report)
        if cyclic:
            ck('same integer double root across all windows', common(1)==0 and common.derivative()(1)==0)
        print(json.dumps(dict(test='window',label=label,**report)),flush=True)
    print(json.dumps(dict(test='window_summary',label=label,union_rank=fmpz_mat(union).rank(),union_gcd=[int(c) for c in common],last_margin=reports[-1]['V']-reports[-1]['U']-max(r['H'] for r in reports[-1]['rows']))),flush=True)
    expected_cyclic = cyclic or label == 'H1 splice, cyclic prefix'
    ck('retained union rank', fmpz_mat(union).rank() == (10 if expected_cyclic else 12))
    ck('retained common polynomial', common == (fmpz_poly([-1, 1])**3 if expected_cyclic else fmpz_poly(1)))
