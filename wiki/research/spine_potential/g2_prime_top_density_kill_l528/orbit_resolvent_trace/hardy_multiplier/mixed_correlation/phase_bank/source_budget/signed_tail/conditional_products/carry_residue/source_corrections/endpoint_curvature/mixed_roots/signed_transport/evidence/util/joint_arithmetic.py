"""Finite residue dictionaries and exact pair coherence, from native steps."""
from arithmetic import affine, orbit, residue, step, v2


def require(ok, message):
    if not ok:
        raise ValueError(message)


def collect():
    pairs = 0
    for a, c in ((3, 1), (3, -1), (5, 1)):
        for x in range(1, 301):
            for delta in range(1, 129):
                k = v2(delta)
                left, right, odd = x, x+delta, 0
                for _ in range(k):
                    require(left % 2 == right % 2, "parity coherence before separation")
                    odd += left % 2
                    left, right = step(left, a, c), step(right, a, c)
                require(left % 2 != right % 2, "parity separation at exact valuation")
                require(right-left == a**odd * (delta//2**k), "exact final odd difference")
                pairs += 1
    cases = [
        (9, 8, 0, 2, 5, ('110', '101'), (0, 7)),
        (2187, 2048, 0, 128, 17, ('11110111000', '11110110100'), (0, 221)),
        (243, 128, -9, 36, 5, ('1110110', '1101110'), (19, 88)),
    ]
    records = []
    for p, q, c, A, B, words, guards in cases:
        cylinders = []
        for e, word in enumerate(words):
            bits = tuple(map(int, word))
            ap, intercept, aq = affine(bits)
            require((ap, aq) == (p, q), "complete native block slope")
            require(intercept == (p-q)*B + A*(c+e), "block affine dictionary")
            cylinders.append(residue(bits) % q)
        tested = 0
        for g0 in range(1, q+1):
            # Use one positive representative for this residue check only.
            g = g0 + q
            x = A*g-B
            allowed = g % q in guards
            num = p*g+c
            gp = -(-num//q)
            e = q*gp-num
            require(allowed == (e in (0, 1)), "both directions of ceiling guard")
            if not allowed:
                continue
            require(g % q == guards[e], "digit labels retained")
            bits = tuple(map(int, words[e]))
            xs = orbit(x, len(bits)+1)
            require(tuple(y % 2 for y in xs[:-1]) == bits, "native intermediate parity word")
            require(xs[-1] == A*gp-B, "native endpoint is same dictionary state")
            require(x % q == cylinders[e], "native residue cylinder")
            tested += 1
        records.append(dict(p=p, q=q, offset=c, scale=A, shift=B,
                            words=words, guards=guards, cylinders=cylinders,
                            full_residue_period_checked=q, allowed_rows=tested))
    return dict(coherence_pairs=pairs, dictionaries=records)
