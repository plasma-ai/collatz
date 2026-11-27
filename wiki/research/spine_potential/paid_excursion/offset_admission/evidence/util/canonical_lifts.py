"""Canonical reset chain and compressed post-exhaustion finite realization."""

from fractions import Fraction as F
from late_tail_controls import tail_target, v2, need


def chain(J):
    t = F(1, 4)
    word = []
    ks = []
    betas = [t]
    for _ in range(J):
        k = 0
        while t <= 1:
            t *= F(3, 2)
            word.append(1)
            k += 1
        t = (t - 1) / 2
        word.append(0)
        ks.append(k)
        betas.append(t)
        need(0 < t < F(1, 4), 'strict canonical post-even state')
    return ks, betas, word


def residue(word):
    r = x = 0
    p = 1
    for n, e in enumerate(word):
        b = (e - x) % 2
        r += b << n
        x += b * p
        x = (3 * x + 1) // 2 if e else x // 2
        p *= 3 if e else 1
    return r


def lift(J, h=1):
    ks, betas, word = chain(J)
    L = h + 7
    target, q = tail_target([L] + ks)
    rbase = 89 * (1 << h)

    def quotient(s, bits):
        mod = 1 << (h + 2 + bits)
        return (
            ((pow(243, rbase * s, mod) - 1) >> (h + 2)) * pow(179, -1, 1 << bits)
        ) % (1 << bits)

    s = 1
    for i in range(1, q):
        if (quotient(s, i + 1) - target) % (1 << (i + 1)):
            s += 1 << i
        need((quotient(s, i + 1) - target) % (1 << (i + 1)) == 0, 'exact lifting')
    need(s % 2 == 1, 'odd lift')
    cur = target
    bits = q
    for k, knext in zip([L] + ks, ks):
        num = (pow(3, k, 1 << bits) * cur + 1) % (1 << bits)
        need(v2(num) == knext + 1, 'all prescribed native valuations')
        bits -= knext + 1
        cur = (num >> (knext + 1)) % (1 << bits)
    # Unlike the >=5 construction, k=4 is legal only with its full endpoint.
    terminal = betas[-1] / 2
    t = terminal
    starts = [t]
    for j in range(J - 1, -1, -1):
        t = F(2, 3) ** ks[j] * (1 + 2 * t)
        need(0 < t < betas[j] <= F(1, 4), 'partial k=4 branch paid exactly')
        need(1 < F(3, 2) ** ks[j] * t < F(3, 2), 'correct crossing')
        starts.append(t)
    tlong = F(2, 3) ** L * (1 + 2 * t)
    need(0 < tlong < F(32, 179), 'periodic-five prefix admits the tail')
    r = rbase * s
    b = 6 * r - 2
    tailstart = 6 * r + L + 1
    need(tailstart > b, 'canonical tail after actual original exhaustion')
    return dict(
        J=J,
        ks=ks,
        s=s,
        r=r,
        q=q,
        original_formula=f'(32*64^{r}-211)/179',
        source_bits=b,
        canonical_start=tailstart,
        complete_endpoint=tailstart + len(word),
        terminal_offset=str(terminal),
        canonical_initial_offset=str(t),
        long_initial_offset=str(tlong),
        all_native_valuations=True,
        all_real_endpoints=True,
        standalone_canonical_residue=residue(word),
        canonical_word_length=len(word),
    )
