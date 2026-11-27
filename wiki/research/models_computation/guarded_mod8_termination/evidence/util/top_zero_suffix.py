"""Replace the -5 wall by a rational wall to freeze a polynomial suffix cost.

Finite exact test for Y_top + J^2, J the one run just before terminal 011.
The retained exact alignment indices and source are checked without floating point.
The full segment guard is proved by the common low residue, not sampled.
"""
from fractions import Fraction
from pathlib import Path
import json


from support_checks_common import CHECKER, require as need, output_file


def T(n):
    return (3*n+1)//2 if n & 1 else n//2


def top_z(n):
    word = bin(n)[3:]
    need('1' in word, 'non-power of two')
    return len(word)-len(word.lstrip('0'))


def J(n):
    word = bin(n)[2:]
    if not word.endswith('011'):
        return 0
    pre = word[:-3]
    return len(pre)-len(pre.rstrip('1'))


word = '110'*5+'10'
m = len(word)
a = 3**word.count('1')
b = 0
for i, c in enumerate(word):
    if c == '1':
        b = 3*b+(1 << i)
D = a-(1 << m)
need((a,b,m,D) == (177147,426983,17,46075), 'affine coefficients')
need('111' not in word*3, 'cyclic guard pattern')
s = 64
res = (-b*pow(D, -1, 1 << s)) % (1 << s)
probe = res
for c in (word*3)[:m+7]:
    need(probe % 2 == int(c), 'rational fixed-point residue has declared parities')
    probe = T(probe)
need(J(res) == 13, 'fixed suffix counter')

inputs = json.loads((Path(__file__).resolve().parent.parent /
                          'assets' / 'rational_wall_input.json').read_text())
Bs = inputs['B']
BL = Bs[-1]
z = int(inputs['z_hex'], 16)
need(Bs == sorted(set(Bs)) and Bs[0] == 0, 'distinct ordered block indices')
need(pow(2, s+m*BL, D)*z % D == b % D, 'source integrality congruence')
need(z % 3 == 0 and z & 1, 'unit-compatible z')


def point(B):
    numerator = (pow(a,B)*z << (s+m*(BL-B)))-b
    need(numerator % D == 0, 'integer endpoint')
    return numerator//D


xs = [point(B) for B in Bs]
zs = [top_z(n) for n in xs]
js = [J(n) for n in xs]
values = [(1 << k)+j*j for k,j in zip(zs,js)]
need(zs == [2,4,6,8,10,12,14], 'exact leading-digit alignments')
need(js == [13]*len(xs), 'constant suffix cost')
need(all(x < y for x,y in zip(values,values[1:])), 'six strict lower increases')
for n in xs:
    need(n > 0 and n % 3 == 1 and n % (1 << s) == res, 'positive guarded-unit residue')
    for c in word:
        need(n % 2 == int(c), 'one full exact block')
        n = T(n)
for i in range(len(Bs)-1):
    gap = Bs[i+1]-Bs[i]
    need((D*xs[i+1]+b) << (m*gap) == pow(a,gap)*(D*xs[i]+b),
         'exact all-block segment identity')

out = {'checks': 'PASS', 'word': word, 'a': a, 'b': b, 'm': m, 'D': D,
       'fixed_point': str(Fraction(-b,D)), 's': s, 'z_hex': hex(z),
       'B': Bs, 'top_zero_runs': zs, 'suffix_one_runs': js,
       'Y_top_plus_J_squared': values, 'endpoint_bits': [n.bit_length() for n in xs],
       'guard_method': 'common 64-bit fixed-point residue and cyclic 111-free block',
       'total_shortcut_steps': m*BL}
output_file('top_zero_suffix.json').write_text(json.dumps(out, indent=2)+'\n')
print(json.dumps(out, indent=2))

raise SystemExit(CHECKER.finish())
