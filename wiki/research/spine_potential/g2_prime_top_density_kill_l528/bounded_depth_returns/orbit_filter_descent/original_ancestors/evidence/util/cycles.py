"""All-length signed-cycle-prefix family at the original source 507."""

from .exact import T, trace, order

CYCLE = [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]


def search(N, cycles=(CYCLE,)):
    n = 8**N - 5
    u0, d0 = order(n)
    x = n
    hits = []
    checked = 0
    for t in range(3 * N + 1):
        for cycle in cycles:
            for phase, start in enumerate(cycle):
                a = order(-start)[1]
                for L in range(a + 1):
                    modulus = 3**L
                    k = 0
                    while 2**k * x + 1 <= modulus * 2 ** order(x)[1] * u0:
                        numerator = 2**k * x + 1
                        if numerator % modulus == 0:
                            z = 2**L * (numerator // modulus) - 1
                            checked += 1
                            if z > 0 and order(z) < (u0, d0):
                                word = '1' * L + '0' * k
                                if not trace(z, len(word))[:2] == (x, word):
                                    raise ValueError(
                                        'Failed obligation: trace(z, len(word))[:2] == (x, word)'
                                    )
                                hits.append(
                                    dict(
                                        t=t,
                                        L=L,
                                        k=k,
                                        phase=start,
                                        z=z,
                                        word=word,
                                        order=order(z),
                                    )
                                )
                        k += 1
                Z = 2**a * u0 + start - 1
                max_L = Z.bit_length() - 1
                s = 0
                word = ''
                for L in range(1, max_L + 1):
                    old = cycle[(phase + L - 1) % len(cycle)]
                    word += str(old & 1)
                    s += old & 1
                    if L <= a:
                        continue
                    end = cycle[(phase + L) % len(cycle)]
                    if not trace(-start, L)[:2] == (-end, word):
                        raise ValueError(
                            'Failed obligation: trace(-start, L)[:2] == (-end, word)'
                        )
                    room = 3**s * Z // 2**L - end
                    k = 0
                    while 2**k * x <= room:
                        numerator = 2**k * x + end
                        if numerator % 3**s == 0:
                            z = -start + 2**L * (numerator // 3**s)
                            checked += 1
                            if not z <= 2**a * u0 - 1:
                                raise ValueError(
                                    'Failed obligation: z <= 2 ** a * u0 - 1'
                                )
                            if z > 0 and order(z) < (u0, d0):
                                full_word = word + '0' * k
                                if not order(z)[1] == a:
                                    raise ValueError(
                                        'Failed obligation: order(z)[1] == a'
                                    )
                                if not trace(z, len(full_word))[:2] == (x, full_word):
                                    raise ValueError(
                                        'Failed obligation: trace(z, len(full_word))[:2] == (x, full_word)'
                                    )
                                hits.append(
                                    dict(
                                        t=t,
                                        L=L,
                                        k=k,
                                        phase=start,
                                        z=z,
                                        word=full_word,
                                        order=order(z),
                                    )
                                )
                        k += 1
        x = T(x)
    hits.sort(key=lambda h: (h['order'], h['L'] + h['k'], h['t']))
    return dict(
        N=N,
        n=n,
        source_order=(u0, d0),
        checked_integral=checked,
        hits=len(hits),
        first=hits[:4],
    )


def independent_507():
    """Forward check of every potentially paid source, with derived bounds.

    Both cycles start with at most four ones. An inverse prefix that includes
    its first zero has depth at most four. A prefix of ones alone, with k=0,
    has depth at most d(x_t)+4 <= 6 in the ten given input states. Thus every
    paid source for this complete family is at most 64*127-1.
    """
    states = trace(507, 9)[2]
    if not max((order(x)[1] for x in states)) == 2:
        raise ValueError('Failed obligation: max((order(x)[1] for x in states)) == 2')
    phases = CYCLE + [5, 7, 10]
    checked = 0
    hits = []
    for z in range(1, 64 * 127):
        if order(z) >= (127, 2):
            continue
        checked += 1
        for b in phases:
            Lmax = (z + b & -(z + b)).bit_length() - 1
            value = z
            for L in range(Lmax + 1):
                y, k = (value, 0)
                while True:
                    if y in states:
                        hits.append((z, b, L, k, states.index(y)))
                    if y % 2:
                        break
                    y //= 2
                    k += 1
                value = T(value)
    if not not hits:
        raise ValueError('Failed obligation: not hits')
    return dict(
        n=507,
        max_source=64 * 127 - 1,
        paid_sources_checked=checked,
        input_states=states,
        hits=hits,
    )


def check():
    row = search(3, (CYCLE, [5, 7, 10]))
    if row['hits'] != 0:
        raise ValueError('signed cycle family pays at 507')
    row = independent_507()
    if row['paid_sources_checked'] != 505 or row['input_states'] != [
        507,
        761,
        1142,
        571,
        857,
        1286,
        643,
        965,
        1448,
        724,
    ]:
        raise ValueError('forward exhaustive family scope')
