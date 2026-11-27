"""Finite lifts with paid source height, and exact source-one growth data."""

from paths import OUT, SLOW_PATH
from checks import require
import json
import math
from decimal import Decimal, localcontext



def realize(word):
    n = s = b = 0
    for d, k, c in word:
        b = 3**d * b + (1 << n) * c
        s += d
        n += k
    modulus = 1 << (n + 1)
    # Force terminal bank odd, as well as every earlier congruence.
    m0 = ((1 << n) - b) * pow(3, -s, modulus) % modulus
    require(m0 > 0 and m0 % 2, 'prefix_lifts: m0 > 0 and m0 % 2')
    if m0 % 3 == 0:
        m0 += modulus
    require(m0 < (1 << (n + 2)), 'prefix_lifts: m0 < 1 << n + 2')
    m = m0
    clock = 0
    for d, k, c in word:
        m, rem = divmod(3**d*m+c, 1 << k)
        clock += k
        require(rem == 0 and math.gcd(m*c, 6) == 1, 'prefix_lifts: rem == 0 and math.gcd(m * c, 6) == 1')
        require(c**1000 <= 1 << (951*k), 'prefix_lifts: c ** 1000 <= 1 << 951 * k')
        # Uniform c=1 real envelope, independent of the length/word/source.
        require(m * (1 << clock) < 2 * m0 * 3**clock, 'prefix_lifts: m * (1 << clock) < 2 * m0 * 3 ** clock')
    return dict(edges=len(word), N=n, S=s, source=str(m0),
                source_bits=m0.bit_length(), terminal=str(m))


def main():
    controls = []
    for size in [2, 4, 8, 16, 32]:
        word = [(2, 20+3*i, 1) for i in range(size)]
        controls.append(realize(word))
    local_count_failures = []
    for q in [1, 3, 8, 32]:
        # Repeated (D,K,C)=(2,4,7) loops at source one, followed by
        # an arbitrarily large D at K=3. The real envelope has c=0.
        nclock = 16*q
        d, k, c = 4*q+1, 3, 5
        terminal = (3**d+c) >> k
        require(3**d+c == (1 << k)*terminal, 'prefix_lifts: 3 ** d + c == (1 << k) * terminal')
        require(math.gcd(terminal*c, 6) == 1, 'prefix_lifts: math.gcd(terminal * c, 6) == 1')
        require(c**1000 <= 1 << (951*k), 'prefix_lifts: c ** 1000 <= 1 << 951 * k')
        nclock += k
        require(terminal*(1 << nclock) <= 3**nclock, 'prefix_lifts: terminal * (1 << nclock) <= 3 ** nclock')
        local_count_failures.append(dict(loops=4*q, D=d, K=k, C=c,
                                         source=1, growth_constant=0,
                                         terminal=str(terminal)))
    seven = []
    m = 1
    for d,k,c in [(3,2,1), (2,7,65)]:
        nxt, rem = divmod(3**d*m+c, 1 << k)
        require(rem == 0, 'prefix_lifts: rem == 0')
        seven.append(dict(m=m, D=d, K=k, C=c, next=nxt))
        m = nxt
    for j in range(1, 33):
        c = 4**j-3**j
        require((3**j+c) == (1 << (2*j)), 'prefix_lifts: 3 ** j + c == 1 << 2 * j')
        if j >= 5:
            require(c**1000 > 1 << (951*2*j), 'prefix_lifts: c ** 1000 > 1 << 951 * 2 * j')
    saved = json.loads(SLOW_PATH.read_text())
    m = 1
    n = s = 0
    rows = []
    for i, edge in enumerate(saved['sequence'], 1):
        d, k, c = edge['D'], edge['K'], int(edge['C'])
        m, rem = divmod(3**d*m+c, 1 << k)
        require(rem == 0, 'prefix_lifts: rem == 0')
        n += k
        s += d
        if i in [1, 2, 8, 16, 32, 64, 128, 256]:
            numerator = (1 << n)*m
            denominator = 3**s
            require(math.gcd(numerator, denominator) == 1, 'prefix_lifts: math.gcd(numerator, denominator) == 1')
            with localcontext() as ctx:
                ctx.prec = 50
                correction = (Decimal(numerator)/Decimal(denominator)).ln()/Decimal(2).ln()
            rows.append(dict(edges=i, N=n, S=s,
                             log2_normalized_bank=str(correction),
                             normalized_bank_height_bits=numerator.bit_length()))
    result = dict(finite_increasing_clock_realizers=controls,
                  false_local_clock_bound=local_count_failures,
                  actual_seven_prefix=seven,
                  actual_source_one_normalized_heights=rows)
    (OUT/'lift_results.json').write_text(json.dumps(result, indent=2)+'\n')
    for row in controls:
        print(json.dumps({k:v for k,v in row.items() if k not in ['source', 'terminal']}), flush=True)
    for row in rows:
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
