"""Exact first tests for fixed and parametric proper-height rewrites.

No success cache is read.  The complete source scans below certify only the
listed finite Mersenne inputs; the template obstruction has a separate proof.
"""
from fractions import Fraction
import json
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parents[1] / 'output'
OUTPUT_DIR.mkdir(exist_ok=True)


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def height(n):
    u = n + 1
    a = (u & -u).bit_length() - 1
    return (1 << a) * (u >> a) ** 9


def trace(n):
    states, bits, seen = [], [], set()
    while n not in seen:
        need(len(states) < 20000, "unresolved finite source orbit")
        seen.add(n)
        states.append(n)
        b = n & 1
        bits.append(str(b))
        n = (3*n+1)//2 if b else n//2
    need(n in (1, 2), "unclassified finite source cycle")
    return states, ''.join(bits)


def sublevel(bound):
    a = 0
    result = []
    while 1 << a < bound:
        q = 1
        while (1 << a) * q**9 < bound:
            n = (1 << a)*q - 1
            if n > 0:
                result.append(n)
            q += 2
        a += 1
    need(len(result) == len(set(result)), "unique odd-part enumeration")
    return sorted(result)


def affine(word):
    p, C = 0, 0
    for t, bit in enumerate(word):
        if bit == '1':
            C = 3*C + (1 << t)
            p += 1
    return p, C


def replay(n, word):
    for bit in word:
        need(n % 2 == int(bit), "literal parity")
        n = (3*n+1)//2 if bit == '1' else n//2
    return n


# All formal suffix words with numerator -1 at the formal centre -1.
# The proof excludes p>=2: first symbol must be zero, so
# C >= 2*(3**p - 2**p) > 3**p-1.
suffix_checks, suffix_rows = 0, []
for length in range(17):
    hits = []
    for mask in range(1 << length):
        word = format(mask, f'0{length}b') if length else ''
        p, C = affine(word)
        suffix_checks += 1
        if C - 3**p == -1:
            hits.append(word)
    expected = ['0'*length]
    if length >= 2:
        expected.append('01' + '0'*(length-2))
    need(hits == expected, "complete dyadic-minus-one suffix classification")
    suffix_rows.append({'length': length, 'hits': hits})


# A deliberately source-dependent mixed-word certificate for the old 31
# obstruction extends to an entire ordinary binary cylinder.  The actual
# pair is discovered from complete traces, then checked as an affine family.
states31, word31 = trace(31)
t31 = states31.index(23)
w31 = word31[:t31]
p31, C31 = affine(w31)
need(t31 == 56 and p31 == 35, "31 mixed-word counts")
need(replay(15, '1') == states31[t31], "31 literal donor")
# n=31+2**60*k, m=15+2**5*3**34*k.  Both shifted valuations are fixed.
cylinder_checks = []
for k in (0, 1, 2, 3, 19, 2**40+1):
    n = 31+(1 << 60)*k
    m = 15+(1 << 5)*3**34*k
    need(replay(n, w31) == replay(m, '1'), "mixed cylinder common future")
    need((n+1) % 64 == 32 and (m+1) % 32 == 16, "fixed source valuations")
    ratio = Fraction(height(m), height(n))
    need(ratio == Fraction(1, 2)*Fraction(1+2*3**34*k, 1+(1 << 55)*k)**9,
         "exact cylinder price")
    need(ratio <= Fraction(1, 2), "original-source cylinder budget")
    cylinder_checks.append({'k': k, 'n': n, 'm': m, 'ratio': str(ratio)})
need(2*3**34 < 1 << 55, "cylinder slope dominance")


# D=2**k-1 has literal first burst 1**D, then 01 and k zeros.
# Scan the ENTIRE strict J sublevel through completed finite orbits for
# k<=6.  There is no cap on an incoming word's length in this finite census.
mersenne_rows, total_visits = [], 0
for k in range(2, 7):
    D = (1 << k)-1
    n = (1 << D)-1
    z = (3**(D+1)-1) // (1 << (k+2))
    prefix = '1'*D + '01' + '0'*k
    need(replay(n, prefix) == z, "LTE reset word")
    need(z % 8 == 5, "reset odd part is 5 mod 8")
    if k >= 3:
        need(z > 1 << D, "reset exceeds the original whole height budget")
    pool = sublevel(1 << D)
    hit = {}
    for m in pool:
        states, word = trace(m)
        total_visits += len(states)
        for s, y in enumerate(states):
            if y not in hit or height(m) < height(hit[y][0]):
                hit[y] = (m, word[:s])
    states, word = trace(n)
    total_visits += len(states)
    first = next(t for t, y in enumerate(states) if y in hit)
    m, v = hit[states[first]]
    need(height(m) < height(n), "complete-pool donor is paid")
    need(replay(m, v) == replay(n, word[:first]), "complete-pool literal join")
    first_forward = next(t for t, y in enumerate(states) if height(y) < height(n))
    mersenne_rows.append({'k': k, 'D': D, 'n': n, 'pool_size': len(pool),
                          'reset_time': len(prefix), 'reset': z,
                          'reset_over_original_J': str(Fraction(z, 1 << D)),
                          'first_J_join': first, 'first_forward_J_drop': first_forward,
                          'endpoint': states[first], 'donor': m,
                          'donor_word': v, 'original_word': word[:first],
                          'donor_J': height(m)})


# Unit scope of the conductor macro at the first 110 endpoint.
unit_cells = []
for r in (2050, 4237, 6424):
    modulus = 3**8
    binary = 8
    n = 3 + binary*((r-3)*pow(binary, -1, modulus) % modulus)
    m = (2048*n-1547)//2187
    need(2187*m == 2048*n-1547, "macro integrality")
    need(replay(n, '110') == replay(m, '11111110010010'), "macro endpoint")
    need((m % 3 != 0) == (r != 6424), "exact donor unit scope")
    unit_cells.append({'n_mod_6561': r, 'least_n': n, 'm': m, 'unit': bool(m % 3)})


report = {'suffix_checks': suffix_checks, 'suffix_rows': suffix_rows,
          'mixed_word_31': {'w': w31, 'p': p31, 'C': C31,
                            'cylinder_checks': cylinder_checks},
          'mersenne_rows': mersenne_rows, 'complete_trace_visits': total_visits,
          'conductor_unit_cells': unit_cells}
(OUTPUT_DIR / 'press_templates.json').write_text(json.dumps(report, indent=2)+'\n')
print(json.dumps({'suffix_checks': suffix_checks,
                  'complete_trace_visits': total_visits,
                  'mersenne_rows': [{key: value for key, value in r.items()
                                    if key not in ('original_word', 'donor_word')}
                                   for r in mersenne_rows],
                  'conductor_unit_cells': unit_cells}, indent=2))
