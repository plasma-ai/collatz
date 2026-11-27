"""Signed fourth-power boundary accounting and positive-defect first test."""
from fractions import Fraction as Q
import json
import math
from support import OUTPUT
from ownership import path, step, sign


def mul(a, b):
    return (a[0]*b[0]+6*a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def power(a, n):
    z = (Q(1), Q(0))
    for _ in range(n):
        z = mul(z, a)
    return z


def positive(a):
    d = math.lcm(a[0].denominator, a[1].denominator)
    return sign(int(d*a[0]), int(d*a[1])) > 0


def run():
    data = json.loads((OUTPUT/'wide_window.json').read_text())
    f = {}
    for row in data['rows']:
        v = row['fresh']
        p = path(v['owner'], v['time'])
        f[row['y']] = (Q(p[0],p[2]), Q(p[1],p[2]))
    rows = []
    for n in (13,20,27,31,103,159,303,395,433):
        x = n
        seen = set()
        lam = Q(1)
        signed = (Q(0),Q(0))
        charge = (Q(0),Q(0))
        pos_edges = []
        while x not in seen:
            if not (x in f):
                raise AssertionError(('uncovered boundary', n, x))
            seen.add(x)
            y = step(x)
            if not (y in f):
                raise AssertionError(('uncovered target', n, y))
            c = Q(3 if x&1 else 1,2)
            d = (c*f[x][0]-f[y][0], c*f[x][1]-f[y][1])
            lam *= c
            signed = (c*signed[0]+d[0], c*signed[1]+d[1])
            if not (signed == (lam * f[n][0] - f[y][0], lam * f[n][1] - f[y][1])):
                raise AssertionError('signed == (lam * f[n][0] - f[y][0], lam * f[n][1] - f[y][1])')
            if positive(d):
                pos_edges.append([x,y])
            else:
                d = (Q(0),Q(0))
            charge = (c*charge[0]+d[0], c*charge[1]+d[1])
            if not (not positive((signed[0] - charge[0], signed[1] - charge[1]))):
                raise AssertionError('not positive((signed[0] - charge[0], signed[1] - charge[1]))')
            q = power(charge,25)
            if not (not positive((q[0] - (y + 1) ** 12, q[1]))):
                raise AssertionError('not positive((q[0] - (y + 1) ** 12, q[1]))')
            q = power(charge,5)
            if not (not positive((q[0] - (y + 1) ** 4, q[1]))):
                raise AssertionError('not positive((q[0] - (y + 1) ** 4, q[1]))')
            x = y
        if not (x in (1, 2)):
            raise AssertionError('x in (1, 2)')
        # Cycle edges have no positive defect, so the complete future charge
        # contracts by 3/4 per cycle; no cycle term has been killed.
        for z in (1,2):
            y = step(z)
            c = Q(3 if z&1 else 1,2)
            if not (not positive((c * f[z][0] - f[y][0], c * f[z][1] - f[y][1]))):
                raise AssertionError('not positive((c * f[z][0] - f[y][0], c * f[z][1] - f[y][1]))')
        rows.append({'source':n,'distinct_points':len(seen),'positive_edges':pos_edges})
    print(json.dumps({'test':'signed_and_positive_defect_transport','rows':rows,
                      'ceiling':'charge(y) <= (y+1)^(12/25)',
                      'relaxed_ceiling':'charge(y) <= (y+1)^(4/5)',
                      'scope':'complete finite control paths only; the global charge budget is open'}))
