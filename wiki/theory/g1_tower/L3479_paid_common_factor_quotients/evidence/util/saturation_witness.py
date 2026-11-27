"""Test the new all-tape index formula and one exact strict-containment witness."""

import json
from flint import fmpq
from .projected_layers import short, lib
from .prefix_saturation import saturated


def vp3(x):
    x = fmpq(x)
    if not x:
        return 'infinity'
    p, q = (abs(int(x.p)), int(x.q))
    v = 0
    while p % 3 == 0:
        p //= 3
        v += 1
    while q % 3 == 0:
        q //= 3
        v -= 1
    return v


def witness():
    _, h, W, E = short.source(1, 'zero', 0)
    cof = [h[2] ** 2 - h[1] * h[3], h[1] * h[4] - h[2] * h[3], h[3] ** 2 - h[2] * h[4]]
    qrat = [fmpq(3**401, 2**91) * x for x in cof]
    lib.ck(
        all((x.q == 1 for x in qrat)),
        'exact certificate: all((x.q == 1 for x in qrat))',
    )
    q = [int(x.p) for x in qrat]
    p = lib.prefix(q, h, 4)
    lib.ck(
        lib.coefficient(q, h, 3) == lib.coefficient(q, h, 4) == 0,
        'exact certificate: lib.coefficient(q, h, 3) == lib.coefficient(q, h, 4) == 0',
    )
    lib.ck(
        [vp3(x) for x in q] == [182, 63, 2],
        'exact certificate: [vp3(x) for x in q] == [182, 63, 2]',
    )
    lib.ck(
        [lib.v2(x) for x in q] == [57, 148, 239],
        'exact certificate: [lib.v2(x) for x in q] == [57, 148, 239]',
    )
    lib.ck(
        [vp3(x) for x in W] == [185, 95, 34],
        'exact certificate: [vp3(x) for x in W] == [185, 95, 34]',
    )
    lib.ck(
        all((q[j] % (W[j] & -W[j]) == 0 for j in range(3))),
        'exact certificate: all((q[j] % (W[j] & -W[j]) == 0 for j in range(3)))',
    )
    lib.ck(
        all((q[j] % W[j] != 0 for j in range(3))),
        'exact certificate: all((q[j] % W[j] != 0 for j in range(3)))',
    )
    lib.ck(
        lib.v2(lib.coefficient(q, h, 5)) >= E,
        'exact certificate: lib.v2(lib.coefficient(q, h, 5)) >= E',
    )
    return dict(
        test='strict_containment',
        n=1,
        s=0,
        tape='zero',
        Q_v3=[vp3(x) for x in q],
        Q_v2=[lib.v2(x) for x in q],
        old_W_v3=[vp3(x) for x in W],
        full_prefix_integral=True,
        contacts=[3, 4],
        E=E,
        full_bits=sum(map(abs, q + p)).bit_length(),
    )
