"""Exact first tests of saturation, persistence, and finite escape mass.

Every mask is the complete exit/cycle decision in a finite integer graph.
The quinary map uses all annular odd sources, not its empty selected set.
Rational scale 2**floor(41 log2(A)/32) replaces A**(41/32) within factor two.
Complete maxima are recorded for every ternary-plus carrying root. A cap in
either other map is an explicit unresolved future, never a divergence claim.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction

from util.finite_forks import measure
from util.graph import boundary_graph, step


def maximum(v, q, c):
    seen = set()
    peak = v
    for _ in range(20000):
        if v in seen:
            return peak, 'cycle'
        if v.bit_length() > 400:
            return peak, 'unresolved_400_bits'
        seen.add(v)
        v = step(v, q, c)
        peak = max(peak, v)
    return peak, 'unresolved_20000_steps'


def run(A, q, c, selected):
    H = 2 * A
    K = 32 * (A.bit_length() - 1) + 7
    ann, _ = boundary_graph(A // 2, H, q, c)
    full, _ = boundary_graph(1, H, q, c)
    src = [
        n
        for n in range(A + 1 if selected else A // 2 + 1, H, 2)
        if not selected or ((q * n + c) % 4 == 0 and q * n + c < 4 * A)
    ]
    support = {ann[n] for n in src if 0 < ann[n] < A // 2}
    incoming = defaultdict(Counter)
    paths = {}
    labels = {}
    for b in support:
        if full[b] < H:
            continue
        v = b
        odd = []
        seen = set()
        while v < H:
            if v in seen:
                raise ValueError('cycle assigned an exit label')
            seen.add(v)
            if v % 2:
                odd.append(v)
            v = step(v, q, c)
        paths[b] = odd
        labels[b] = v
        if v != full[b]:
            raise ValueError('first exit disagrees')
        for j in range(1, min(len(odd), K + 1)):
            incoming[odd[j]][odd[j - 1]] += 1
    B = {
        v: sum(cs.values()) ** 2 - sum(z * z for z in cs.values())
        for v, cs in incoming.items()
    }
    B = {v: b for v, b in B.items() if b}
    den = 1 << (41 * (A.bit_length() - 1) // 32)
    W = sum((Fraction(b, 1 << (v.bit_length() - 1)) for v, b in B.items()), Fraction())
    cap = {
        v: min(Fraction(b, (1 << (v.bit_length() - 1)) * den), Fraction(1, v * (v + 1)))
        for v, b in B.items()
    }
    S = sum(cap.values(), Fraction())
    if A <= 2048:
        direct = measure(paths, labels, H, K, direct=True)
        if Fraction(direct['W']) != W:
            raise ValueError('direct ordered pairs disagree')
    # Finite part only: sum_{n>=H}1/[n(n+1)] = 1/H exactly.
    # Many rational denominators make a full exact sum unnecessarily costly;
    # use a dyadic majorant with exactly summed shells instead below.
    # q(n)=2^(-2 floor(log2 n)-1); its total mass is one and tail at H=2^h
    # is 1/H. Each interval [2^r,2^(r+1)) contributes 2^(-r-1).
    mass_scaled = 2 * H  # tail 1/H, at common denominator 2*H**2
    for n in range(1, H):
        if full[n] >= H:
            mass_scaled += (H // (1 << (n.bit_length() - 1))) ** 2
    escape = Fraction(mass_scaled, 2 * H * H)
    if not 0 <= S <= 1:
        raise ValueError('summable saturation cap')
    roots = {}
    for v, b in B.items():
        M, status = maximum(v, q, c)
        if q == 3 and c == 1 and status != 'cycle':
            raise ValueError('unresolved ordinary test root')
        if M < H:
            raise ValueError('a carrying root must reach H')
        roots[str(v)] = dict(B=b, capped=str(cap[v]), peak=str(M), status=status)
    return dict(
        A=A,
        map=[q, c],
        selected=selected,
        K=K,
        sources=len(paths),
        W=str(W),
        normalized=str(W / den),
        capped=str(S),
        capped_float=float(S),
        escape=str(escape),
        escape_float=float(escape),
        roots=roots,
    )
