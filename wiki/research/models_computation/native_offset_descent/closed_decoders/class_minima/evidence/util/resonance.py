from .checks import require

"""N3 first test on actual P/Q types and eligible grouped lengths.

The boundary certificates have denominators supported at two and three, hence
have no resonant conductor prime. Grouped gates use K_h. We test exact gcds
and the necessary determinant-order relation without using its converse.
"""
from pathlib import Path
from math import gcd
import json

ROOT = Path(__file__).resolve().parent


def strip6(d):
    for p in (2, 3):
        while d % p == 0:
            d //= p
    return d


def run():
    den = (629856, 15617223649253376)
    require(
        all((strip6(d) == 1 for d in den)),
        'required: all((strip6(d) == 1 for d in den))',
    )
    rows = []
    total = 0
    for p in range(1, 61):
        for q in range(2, 48):
            n, E = (5 * p + 7 * q, 8 * p + 11 * q)
            D = 2**E - 3**n
            if D <= 0 or 41 * E - 65 * n >= 0:
                continue
            for h in range(2, q + 1):
                if q % h:
                    continue
                K = (2187**h - 2048**h) // 139
                g = gcd(D, K)
                total += 1
                if g > 1:
                    require(
                        pow(2, h * p, g) == 1 and pow(3, h * p, g) == 1,
                        'required: pow(2, h * p, g) == 1 and pow(3, h * p, g) == 1',
                    )
                    rows.append(dict(p=p, q=q, n=n, E=E, h=h, gcd=g, conductor=D))
    out = dict(
        scope='1<=p<=60, 2<=q<=47, positive D, 41E<65n, h|q, h>=2',
        boundary_denominators=den,
        total=total,
        resonant=rows,
    )
    print('boundary denominator six-cores', [strip6(d) for d in den])
    print('grouped pairs', total, 'resonant', len(rows))
    require(total == 241 and len(rows) == 48, 'exact grouped resonance sample')
