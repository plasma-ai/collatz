"""Construct two nearby survivors by successive ternary digits."""
from hf_native import replay

def pair(w):
    if not 'AA' not in w:
        raise ValueError('exact evidence condition failed')
    initial_gap = 3 if w[0] == 'A' else 2
    e = initial_gap
    r = v = 0
    Q = P = 1
    for i, c in enumerate(w):
        if c == 'A':
            if not e == 3:
                raise ValueError('exact evidence condition failed')
            residue = 0
        else:
            if not e == 2:
                raise ValueError('exact evidence condition failed')
            residue = 0 if i + 1 < len(w) and w[i + 1] == 'A' else 2
        lift = (residue - v) * pow(P, -1, 3) % 3
        r += Q * lift
        v += P * lift
        if not v % 3 == residue:
            raise ValueError('exact evidence condition failed')
        if c == 'A':
            v = 2 * v // 3
            e = 2
            P *= 2
        else:
            vn = (4 * v + 1) // 3
            en = (4 * (v + e) + 1) // 3 - vn
            if not en == (3 if residue == 0 else 2):
                raise ValueError('exact evidence condition failed')
            v, e = (vn, en)
            P *= 4
        Q *= 3
    source = r if r else Q
    a, b = (replay(w, source), replay(w, source + initial_gap))
    if not all((y - x in (2, 3) for x, y in zip(a, b))):
        raise ValueError('exact evidence condition failed')
    if not b[-1] - a[-1] == e:
        raise ValueError('exact evidence condition failed')
    return dict(k=len(w), source=source, other=source + initial_gap, initial_gap=initial_gap, final_gap=e, source_bits=source.bit_length(), final=a[-1])
