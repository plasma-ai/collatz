"""One integer per orbit; all selected-prefix costs and signed cyclic controls."""

from checks import require
import json
import random
import sys
from pathlib import Path


from chain import chain, lg, v2
from orbit import anchors_stretches, orbit_chain, select_chain


def profile(n, s):
    w = orbit_chain(n)
    if n == 7:
        w += [1, 0] * 12
    an = anchors_stretches(w)
    selected = [i for i, (c, d) in enumerate(an) if d >= s and c+d < len(w)]
    if len(selected) < 2:
        return None
    start = an[selected[0]][0]
    x = n
    for bit in w[:start]:
        require(bit == (x & 1), 'controls: bit == x & 1')
        x = (3*x+1)//2 if bit else x//2
    ds, sts, _ = select_chain(w, selected)
    M = (x+1) >> ds[0]
    best = None
    for k in range(1, len(ds)):
        ch = chain(ds[:k+1], sts[:k], M)
        loss = ch["K"] - lg(M) - sum(lg(a) for a in ch["A"]) - .01*lg(ch["X"])
        value = loss / k
        if best is None or value > best["loss_per_reset"]:
            best = dict(loss_per_reset=value, k=k, K=ch["K"], loss=loss)
    return dict(seed=n, threshold=s, initial_bank=M, selected_resets=len(ds)-1, best=best)


if __name__ == "__main__":
    rng = random.Random(3780)
    seeds = [7, 27, (1 << 64)-1, 8*3**40-1] + [(1 << 199) | rng.getrandbits(199) | 1 for _ in range(3)]
    for n in seeds:
        for s in [1, 2, 4, 6]:
            row = profile(n, s)
            if row is not None:
                print(json.dumps(row), flush=True)
    for q, eta, expected in [(3, 1, [1, 2]), (3, -1, [5, 7, 10]),
                              (5, 1, [1, 3, 8, 4, 2])]:
        x = expected[0]
        states = []
        for _ in expected:
            states.append(x)
            x = (q*x+eta)//2 if x & 1 else x//2
        require(states == expected and x == expected[0], 'controls: states == expected and x == expected[0]')
        y = (q-2)*x + eta
        d = v2(y)
        m = y >> d
        g = len(expected)-d
        toll = (1 << g)-1
        require((1 << (d+g))*m == q**d*m + eta*toll, 'controls: (1 << d + g) * m == q ** d * m + eta * toll')
        require((1 << (2*(d+g)))*m == q**(2*d)*m + eta*(q**d*toll + (toll << (d+g))), 'controls: (1 << 2 * (d + g)) * m == q ** (2 * d) * m + eta * (q ** d * toll + (toll << d + g))')
        if q == 5:
            require(y % 3 == 1, 'controls: y % 3 == 1')
    print(json.dumps(dict(signed_controls="passed", positive_closing=3**3 < 2**5,
                          multiplier_five_closing=5**3 < 2**5)))
