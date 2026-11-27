"""Proper-height joins, exact sparse sublevels, and control calibrations."""
from fractions import Fraction as F
import json
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parents[1] / 'output'
OUTPUT_DIR.mkdir(exist_ok=True)


def need(value, reason):
    if not value:
        raise RuntimeError(reason)


def height(n):
    q, a = n+1, 0
    while q % 2 == 0:
        q //= 2
        a += 1
    return 2**a*q**9


def sublevel(B):
    sources = []
    a = 0
    while 2**a < B:
        q = 1
        while 2**a*q**9 < B:
            m = 2**a*q-1
            if m > 0:
                need(height(m) < B, 'sublevel')
                sources.append(m)
            q += 2
        a += 1
    return sorted(sources)


def trace(n, multiplier=3, offset=1):
    states, word, seen = [], '', set()
    x = n
    while x not in seen:
        need(len(word) < 10000, 'unresolved finite trace')
        states.append(x)
        seen.add(x)
        b = x % 2
        word += str(b)
        x = (multiplier*x+offset)//2 if b else x//2
    return states, word, x


def family():
    need(2**28 < 3**18, 'strict height factor')
    checks = 0
    for n in range(3, 100000, 8):
        if n % 9 != 4:
            continue
        m = (16*n-1)//9
        need(9*m == 16*n-1 and m > n,
             'ordinary source')
        x = m
        for bit in '11100':
            need(x % 2 == int(bit), 'family parity')
            x = (3*x+1)//2 if bit == '1' else x//2
        need(x == (3*n+1)//2, 'family join')
        ratio = F(height(m), height(n))
        need(ratio == F(2**28, 3**18)*F(2*n+1, 2*n+2)**9 < 1,
             'height payment')
        checks += 1
    return checks


rows = []
for D in range(2, 25):
    n, B = 2**D-1, 2**D
    need(height(n) == B, 'Mersenne height')
    pool = sublevel(B)
    hit = {}
    for m in pool:
        states, word, repeated = trace(m)
        need(repeated in (1, 2), 'unknown sublevel cycle')
        for i, y in enumerate(states):
            if y not in hit or height(m) < height(hit[y][0]):
                hit[y] = (m, word[:i])
    states, word, repeated = trace(n)
    need(repeated in (1, 2), 'unknown test source cycle')
    join = next(t for t, y in enumerate(states) if y in hit)
    forward = next(t for t, y in enumerate(states) if height(y) < B)
    p, clock_cut = 0, None
    for t, bit in enumerate(word, 1):
        p += int(bit)
        if 3**p < 2**t:
            clock_cut = t
            break
    m, donor = hit[states[join]]
    rows.append({'D': D, 'n': n, 'pool_size': len(pool), 'first_J_join': join,
                 'first_forward_J_drop': forward, 'first_clock_drop': clock_cut,
                 'endpoint': states[join], 'donor': m, 'donor_word': donor,
                 'donor_J': height(m)})

# Complete first-endpoint clock tests. For a gain at T(n), positivity bounds
# every possible source by floor(n+1/3)=n. Include nonunit sources as well.
clock_tests = []
for n in (67, 435, 1083, 1731, 2379):
    endpoint = (3*n+1)//2
    best = (F(3, 2), n, '1')
    for m in range(1, n+1):
        states, word, repeated = trace(m)
        need(repeated in (1, 2), 'clock control source cycle')
        for t, y in enumerate(states):
            if y == endpoint:
                k = F(3**word[:t].count('1'), 2**t)
                if k > best[0]:
                    best = (k, m, word[:t])
    clock_tests.append({'n': n, 'endpoint': endpoint, 'clock': str(best[0]),
                        'source': best[1], 'word': best[2]})
need(F(clock_tests[0]['clock']) >= F(27, 16), 'first family domination')

second_family = []
for n in (435, 1083, 1731, 2379):
    m = (256*n+15)//81
    need(81*m == 256*n+15, 'second-family integrality')
    x = m
    for bit in '111110000':
        need(x % 2 == int(bit), 'second-family parity')
        x = (3*x+1)//2 if bit == '1' else x//2
    need(x == (3*n+1)//2, 'second-family endpoint')
    ratio = F(height(m), height(n))
    need(ratio == F(2**48, 3**36)*F(8*n+3, 8*n+8)**9 < F(1, 512),
         'second-family height')
    # The initial all-odd/two-even repair halves J once more.
    m2 = (m-1)//2
    need(height(m2)*2 == height(m), 'HG height price')
    x = m2
    for bit in '11110100':
        need(x % 2 == int(bit), 'HG second-family parity')
        x = (3*x+1)//2 if bit == '1' else x//2
    need(x == (3*n+1)//2, 'HG second-family endpoint')
    second_family.append({'n': n, 'm': m, 'm2': m2,
                           'J_gain': str(F(height(n), height(m)))})

# Same-centre matched-clock Mersenne repair fails already at 7. At a common
# future of two converging sources, a clock ratio that is a power of two can
# be changed by cycle padding only if the length-minus-twice-odd invariant
# agrees. Seven has a new value of this invariant after subtracting D.
mersenne_invariants = []
for D in (1, 2, 3):
    n = 2**D-1
    states, word, _ = trace(n)
    t = states.index(1)
    odd = word[:t].count('1')
    mersenne_invariants.append({'D': D, 'first_one': t, 'odd': odd,
                                'invariant': t-2*odd-D})
need([r['invariant'] for r in mersenne_invariants] == [-1, -1, -2],
     'same-centre obstruction')

# A local rank saving at a later endpoint is not payment at the original
# source. This is the proposed automatic transport repair's exact failure.
states31, _, _ = trace(31)
late = states31.index(445)
need((3*445+1)//8 == 167, 'late original word100')
need((3*(222//2)+1)//2 == 167, 'late donor word01')
need(height(222)*2 == height(445) and height(222) > height(31),
     'late local saving does not pay original rank')

# Exact minus control: the minimum J source 7 on the 5-cycle has no smaller-J
# source in its full component, since the complete sublevel is {1,3}.
need(sublevel(8) == [1, 3], 'minus control pool')
minus_pool_states = set()
for m in sublevel(8):
    states, _, _ = trace(m, offset=-1)
    minus_pool_states.update(states)
minus_states, _, _ = trace(7, offset=-1)
need(set(minus_states) == {5, 7, 10}, 'minus cycle')
need(not minus_pool_states.intersection(minus_states), 'false control gain')

# Five-map control is explicitly finite; no divergence is inferred.
five_pool_states = set()
for m in sublevel(8):
    states, _, _ = trace(m, multiplier=5)
    five_pool_states.update(states)
x = 7
for _ in range(2000):
    need(x not in five_pool_states, 'five finite control unexpectedly joins')
    x = (5*x+1)//2 if x % 2 else x//2
report = {'family_checks': family(), 'mersenne_rows': rows,
          'first_endpoint_clock_tests': clock_tests,
          'second_family': second_family,
          'same_center_invariants': mersenne_invariants,
          'late_transport_failure': {'original': 31, 'original_J': height(31),
                                     'late_time': late, 'late_source': 445,
                                     'donor': 222, 'donor_J': height(222),
                                     'local_ratio': '1/2', 'endpoint': 167},
          'minus_complete_pool': sorted(minus_pool_states),
          'five_complete_pool': sorted(five_pool_states),
          'five_checked_prefix': 2000, 'five_terminal_bits': x.bit_length()}
(OUTPUT_DIR / 'proper_height.json').write_text(json.dumps(report, indent=2)+'\n')
print(json.dumps(report, indent=2))
