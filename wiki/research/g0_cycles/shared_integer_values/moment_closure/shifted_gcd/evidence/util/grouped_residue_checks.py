"""Separate numerator recurrence and exhaustive base-minimum lower bound."""


def run():
    import json
    from fractions import Fraction
    from pathlib import Path

    HERE = Path(__file__).resolve().parents[1] / 'assets'
    d = json.loads((HERE / 'grouped_residue_counterexample.json').read_text())
    w = d['counterexample']['word']
    T = B = C = 0
    prefix_contracting = []
    for t in w:
        C = 3**t*C + 2**(t+5+B)
        T += t
        B += t+8
        prefix_contracting.append(3**T < 2**B)
    r = (-C*pow(3, -T, 2**B)) % 2**B
    if (T, B, C, r) != tuple(d['counterexample'][k] for k in ('T','B','numerator','residue')):
        raise ValueError('witness composition mismatch')
    u = r
    orbit = [u]
    for t in w:
        v = 3**t*u+2**(t+5)
        if v % 2**(t+8):
            raise ValueError('nonintegral return')
        z = u // 2**(t+5)
        if u % 2**(t+5) or z % 2 != 1 or (3**t*z+1) % 8:
            raise ValueError('wrong complete return cylinder')
        u = v // 2**(t+8)
        orbit.append(u)

    # Different state representation from the discovery recursion: compose C
    # directly, and invert 3^T modulo each full prefix power. Prove no length-8
    # positive-closing word has residue below the recorded base a_8.
    m = 8
    limit = d['base_residue']
    tmax = 11*m
    while 3**(tmax+1) < 2**(tmax+1+8*m):
        tmax += 1
    power = [3**j for j in range(tmax+1)]
    inv = [pow(3, -j, 2**(tmax+8*m)) for j in range(tmax+1)]
    visits = 0
    found = None

    def walk(T, B, C, length, word):
        nonlocal visits, found
        visits += 1
        if length == m:
            found = word
            raise ValueError('recorded a_8 is not minimal')
        for t in range(11, tmax-T-11*(m-length-1)+1):
            tt, bb = T+t, B+t+8
            cc = power[t]*C + 2**(B+t+5)
            rr = (-cc*inv[tt]) % 2**bb
            if rr < limit:
                walk(tt, bb, cc, length+1, word+[t])

    walk(0, 0, 0, 0, [])
    base = {'word': d['base_word']}
    TT = BB = CC = 0
    for t in base['word']:
        CC = 3**t*CC + 2**(BB+t+5)
        TT += t
        BB += t+8
    if not 3**TT < 2**BB or (-CC*pow(3,-TT,2**BB)) % 2**BB != limit:
        raise ValueError('base upper bound fails')
    out = dict(word=w, residue=r, orbit=orbit,
               all_prefixes_contract=all(prefix_contracting),
               ratio=str(Fraction(r, limit << 48)),
               a8=limit, a8_independent_search_visits=visits,
               fixed_point=str(Fraction(C, 2**B-3**T)))
    from .support import require
    require(visits == 476849 and d['base_length'] == 8, 'complete residue lower-bound domain')
    require(2**B > 3**T and r < limit*2**48, 'grouped growth is false')
    require(all(prefix_contracting), 'prefix-contraction repair is false too')
    require(orbit[-1] != orbit[0], 'ordinary witness is a nonclosed prefix')
    print('grouped residue: full length-eight lower bound and length-eleven counterexample')
    return out
