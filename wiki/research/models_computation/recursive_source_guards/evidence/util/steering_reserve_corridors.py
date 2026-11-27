"""Exact original-rank admission for arbitrary finite corridor lengths."""
from pathlib import Path
import json
from util.steering_guard_steering import corridor, require, ti, word_map
from util.steering_core import rank
HERE = globals().get('WORK', Path(__file__).resolve().parent.parent / 'output')
out = []
cache = {}
for i in (2, 3, 4, 5, 6, 9, 11, 14):
    r = 1
    while 2 ** (i + r) < 3 ** i:
        r += 1
    require(2 ** (i + r) > 3 ** i and 2 ** (i + r - 1) < 3 ** i, 'least strict decreasing gap')
    edges = (r + 1) // 2
    g = 2 * edges
    if edges not in cache:
        cache[edges] = corridor(edges)
    cor = cache[edges]
    T, B, k0 = (cor['final_length'], cor['k_bits'], cor['k_residue'])
    binary_mod = 2 ** B
    whole_mod = binary_mod * 3 ** i
    classes = []
    for digit in (1, 2):
        lift = (digit * 3 ** (i - 1) - 1 - k0) * pow(binary_mod, -1, 3 ** i) % 3 ** i
        k = k0 + binary_mod * lift
        while k < max(3 * T, g + 1, 5):
            k += whole_mod
        require(k % 2 == 1 and (k + 1) % 3 ** (i - 1) == 0 and ((k + 1) % 3 ** i != 0), 'exact original reserve')
        require(pow(2, k + 1, 3 ** i) == 1 and pow(2, k + 1, 3 ** (i + 1)) != 1, 'primitive core is a ternary unit')
        require(k + 1 > i + g and 2 ** (i + g) > 3 ** i, 'final rank is below old half rank')
        require(k % binary_mod == k0, 'all native quarter guards preserved')
        classes.append(k)
    for t in range(1, T + 1):
        a, c, h = word_map(map(int, cor['source'][:t]))
        delta = c - a + h
        require(0 < delta < 3 ** t, 'positive bounded carry')
    require(27 > 24, 'elementary coefficient inequality for k>=3T')
    out.append(dict(reserve=i, least_gap=r, chosen_even_gap=g, head_length=T, k_classes=sorted(classes), k_modulus=whole_mod, k_lower_bound=max(3 * T, g + 1, 5), final_original_exponent='k-' + str(g)))
i, k, g = (2, 95, 2)
w = (2 ** (k + 1) - 1) // 3 ** i
n = 2 ** i * w - 1
R = n + 1
p = 2 ** (k - g) - 1
m = R // 2 - 1
require(rank(n) == R and rank(m) == R // 2 and (rank(p) < R // 2), 'actual original ranks')
xs = [n]
for _ in range(i + k + 1 + 8):
    xs.append(ti(xs[-1]))
ys = [p]
for _ in range(k - g + 8):
    ys.append(ti(ys[-1]))
ms = [m]
while ms[-1] != 1:
    ms.append(ti(ms[-1]))
require(len(ms) - 1 == k + i and xs[k + i + 1] == 3 ** k - 1, 'ordinary original prefix and failed half deadline')
require(xs[-1] == ys[-1] and xs[-1] & 1, 'actual native unequal-time merger')
require(all((rank(x) >= R for x in xs)), 'no earlier actual source rank reduction')
out.append(dict(actual_instance=dict(i=i, k=k, n=n, old_companion=m, new_companion=p, original_R=R, source_clock=len(xs) - 1, companion_clock=len(ys) - 1, endpoint=xs[-1], atom='1/(4*w^2)')))
(HERE / 'reserve_corridors.json').write_text(json.dumps(out, indent=2) + '\n')
print('Arbitrary-reserve construction first tests:', [(r['reserve'], r['chosen_even_gap'], r['head_length']) for r in out[:-1]])
print('Actual reserve2,k95 merger verified at clocks', len(xs) - 1, len(ys) - 1, 'with no earlier source rank reduction.')
