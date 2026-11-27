"""First test of transporting an exact dual price certificate to every future.
Sufficient cone: C >= C_min and 0 <= 2^t/a_t <= (z+C)/3 at C steps.
A failed inequality refutes that cone certificate, not the trajectory claim.
"""
from shared import need, OUTPUT
from fractions import Fraction as F
from pathlib import Path
import json
from first_return_price import prefixes

def test(r):
    z = r['z']
    j = r['actual_end']
    ps, _ = prefixes(z, j + 1)
    C = F(ps[-1][1], ps[-1][0])
    B = [F(v) * r['endpoint_norm'] for v in r['dual']]
    tests = []
    for name, A, beta, slope, intercept in [('E', B[0] + 3 * B[2], 3 * B[1], F(3), F(3)), ('C_rho0', B[0] + B[2], B[1], F(1), F(1)), ('C_rho1_3', B[0] + F(4, 3) * B[2], B[1], F(4, 3), 1 + F(z, 3))]:
        tests.append(dict(case=name, slope_ok=abs(A) <= slope, endpoint_ok=abs(A * (z + C) + beta) <= intercept + slope * C, slope=str(A), endpoint_lhs=str(A * (z + C) + beta), endpoint_rhs=str(intercept + slope * C)))
    return dict(z=z, T=r['T'], end=r['end'], certificate_end=j, C_min=str(C), beta=list(map(str, B)), valid=all((v['slope_ok'] and v['endpoint_ok'] for v in tests)), tests=tests)

def main():
    rows = json.load(open(OUTPUT / 'odd_scalar_envelope.json'))
    out = [test(r) for r in rows]
    need(all(not r['valid'] for r in out), 'all tested fixed-dual cone conditions fail')
    (OUTPUT / 'dual_transport.json').write_text(json.dumps(out, indent=2) + '\n')
    for r in out:
        print(r, flush=True)
    print('PASS', flush=True)
if __name__ == '__main__':
    main()
