"""Exact compact controls for the numeric-repair tests; no cached successes."""
import math
import sys
from fractions import Fraction as F
from pathlib import Path
ROOT = Path(__file__).resolve().parents[7]
E = Path(__file__).resolve().parents[3] / 'native_traces/evidence'
sys.path.insert(0, str(E))
sys.path.insert(0, str(E / 'util'))
from arithmetic import beta, carry, conductor, follow, literal, oddpart
from trace_folds import traces

def need(p, s):
    if not p:
        raise ValueError(s)
w = [1, 1, 1, 2, 1, 1, 4]
need(literal(w, -1) == [17, 25, 37, 55, 41, 61, 91], 'minus-17 whole cycle')
need((2 ** sum(w) - 3 ** len(w), carry(w)) == (-139, 2363), 'minus-17 module')
need((2 ** sum(w) - 3 ** len(w)) * 17 == -carry(w), 'signed forcing constant in the source module')
need(F(5 * 17 - 5, 16) == 5 and math.gcd(5, 139) == 1, 'seed and nonzero torsion coefficient')
need(follow(5, -1)['word'] == [1, 2], 'shorter literal target')
w = [1] * 6 + [7]
D = 2 ** 13 - 3 ** 7
C = carry(w)
need((D, C) == (6005, 2059), 'coprime formal channel input')
need(math.gcd(7, 13) == 1 and math.gcd(D, 2 ** 5 - 3 ** 3) == 5, 'nonzero common determinant')
need(5 * 1201 == D and C - 5 * 408 == 19, 'formal row certificate')
need(F(1201 * C, D) - 408 == F(19, 5), 'evaluated target')
need(pow(2, 6228, 186793) == 3, 'short unrestricted 186793 vector')
p = 44835377399
R = 19137051330
D = 2 ** 65 - 3 ** 41
need(pow(2, R, p) == 3, 'short unrestricted large-prime vector')
need(math.gcd(pow(2, R, D) - 3, D) == p, 'all-clock gcd exceeds 551')
w = [2, 1, 1, 3, 3, 1, 1, 2]
xs = literal(w, 11)
need(xs == [35, 29, 49, 79, 31, 13, 25, 43] and conductor(w) == 11, 'minus-only native source')
need(carry(w[:4]) == 103 and carry(w[4:]) == 179, 'half carries')
need(282 % 47 == 0 and -76 % 209 != 0, 'minus admission without full plus admission')
need(oddpart((xs[3] + xs[4]) // 11) == 5 and (xs[3] + xs[4]) % 11 == 0, 'non-antipodal unit seed')
w = [1, 2, 1, 1, 1, 1, 2, 2, 1, 1, 1, 2, 1, 1, 3, 2, 3, 1, 3, 2]
d = 499
xs = literal(w, d)
need((min(xs), max(xs)) == (5281, 112055), 'reported source rank')
need(oddpart(xs[2] + xs[6]) == 39, 'reported pair seed')
v = follow(39, d)
need((v['transient'], v['anchor'], v['K'], v['M']) == (1, 77, 19, 3875), 'reported literal target')
literal(v['word'], d)
for i in range(10):
    v = follow(oddpart(xs[i] + xs[i + 10]), d)
    need((v['K'], v['M']) >= (20, 112055) or (v['K'] == 1 and v['anchor'] == d), 'all antipodal seeds fail rank')
w = [1, 1, 1, 3, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 5]
xs, _, ss = traces(w, 3, 13)
need((min(xs), max(xs)) == (131, 1853), 'trace counterexample source')
need(sorted(set(ss)) == [2135, 3235, 3745, 4937, 5663], 'trace seed bank')
for s in set(ss):
    v = follow(s, 13)
    need((v['K'], v['M']) == (15, 1853), 'trace closes at original rank')
for s, tt in [(167, 6), (161, 10)]:
    v = follow(s, 13)
    need((v['K'], v['anchor'], v['transient']) == (1, 1, tt), 'noncanonical native repair')
w = [1, 1, 2] + [1, 1, 3] * 5
d = 149450423
xs = literal(w, d)
need(conductor(w) == d and min(xs) == 1440325153, 'engineered native residue source')
need(math.gcd(len(w), sum(w)) == 1, 'coprime original counts')
need(all(((xs[i] - xs[(i + 3) % 18]) % 4 == 0 for i in range(18))), 'period-3 mod-4 residue word')
y = [F(sum(xs[i::3]), 6) for i in range(3)]
need(y == [F(5876568539, 3), F(3013009481), F(4594239433)], 'period-3 means')
need([(3 * y[i] + d) / y[(i + 1) % 3] for i in range(3)] == [2, 2, F(2199816114, 309293081)], 'failed closing row')
y = [F(sum(xs[i::9]), 2) for i in range(9)]
need(all((z.denominator == 1 and z.numerator % 2 == 1 for z in y)), 'integer odd means at period 9')
need((3 * y[2] + d) / y[3] == F(249170, 44259), 'integer means still fail a row')
need([beta(t) for t in (1, 2, 3, 6, 9)] == [2, 2, 6, 6, 6] and min(xs) > 9 * d, 'all positive-weight proper-divisor targets excluded')
v = follow(187, 5)
need((v['K'], v['M']) == (17, 2773), 'native 17-cycle control')
xs = literal(v['word'], 5)
groups = [[] for _ in range(5)]
for i, x in enumerate(xs):
    groups[i * 5 // 17].append(x)
y = [F(sum(g), len(g)) for g in groups]
need(y[:2] == [F(385), F(3511, 3)] and (3 * y[0] + 5) / y[1] == F(3480, 3511), 'Farey-parent failed first edge')
need(beta(5) == 32 and 187 > 32 * 5, 'arbitrary positive-weight obstruction at parent period')
K, A = (190537, 301994)
num = 3 ** K - 2 ** K
den = 2 ** A - 3 ** K
need(math.gcd(K, A) == 1 and den > 0, 'primitive concentrated word counts')
need(15502072 * den < num < 15502073 * den, 'high normalized minimum')
need(num % den != 0, 'control is rational, not ordinary')
need(F((K - 1) * (A - K), K) == F(21236570952, 190537), 'large exact discrepancy')
for d in (1, 5, 13):
    need(literal([2], d) == [d] and conductor([2]) == 1, 'scaled ordinary control')
print('All compact controls passed; ordinary source coverage remains open.')
