"""Finite countertests of primitive offsets and adjacent valuation rows.

Finite searches supply counterexamples or first tests, never an all-word bound.
No fixed-radius census is performed.
"""
from util.checks import require
from math import gcd

def primitive_search(a, b, length):
    """Visit all mixed cyclic spellings with a cut beginning 0 and ending 1."""
    best = b - a
    best_word = '0'
    checked = 0
    stack = [(1, 0, a, b, b, '0')]
    while stack:
        n, ones, p, q, S, word = stack.pop()
        if n == length:
            continue
        for x in (0, 1):
            pp, qq = (a * 3 ** x * p, b * 2 ** x * q)
            SS = a * 3 ** x * S + qq
            ww = word + str(x)
            if x and qq > pp:
                checked += 1
                d = (qq - pp) // gcd(qq - pp, SS)
                if d < best:
                    best, best_word = (d, ww)
                    z = d * SS // (qq - pp)
                    start = z
                    values = []
                    cores = []
                    for bit in map(int, ww):
                        unit, rem = divmod(z, b * 2 ** bit)
                        require(rem == 0 and unit % 2 == 1, 'exact obligation: rem == 0 and unit % 2 == 1')
                        values.append(z)
                        cores.append(unit)
                        z = a * 3 ** bit * unit + d
                    require(z == start, 'exact obligation: z == start')
                    return dict(a=a, b=b, length=length, checked=checked, counterexample=True, d=d, word=ww, values=values, cores=cores)
            if n + 1 < length:
                stack.append((n + 1, ones + x, pp, qq, SS, ww))
    return dict(a=a, b=b, length=length, checked=checked, counterexample=False, minimum=best, word=best_word)


def check_all():
    rows=[]
    for r, count in [(3,475644),(5,134),(6,2096330),(8,1467439),(11,2097151)]:
        a=3**r
        row=primitive_search(a,1 << a.bit_length(),22)
        require(not row['counterexample'] and row['checked']==count,
                'complete finite three-power offset search')
        rows.append(row)
    for a,b,count in [(99,128,115259),(195,256,124070),(201,256,103558)]:
        row=primitive_search(a,b,18)
        require(not row['counterexample'] and row['checked']==count,
                'finite relaxed offset search')
        rows.append(row)
    row=primitive_search(3**266,2**422,14)
    require(not row['counterexample'] and row['checked']==7497,
            'finite actual-slope offset search')
    rows.append(row)
    return rows
