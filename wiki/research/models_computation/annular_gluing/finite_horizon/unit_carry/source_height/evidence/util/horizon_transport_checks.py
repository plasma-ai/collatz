"""Exact carried-profile identity, native cycles and false cap reset."""

from util.source_cells import H, step
from util.integer_profiles import profile
from util.critical_supports import iroot
from util.deep_sources import require


def run_checks():
    out = dict(tests=0, reset_failures=[], native=[])
    cases = [
        (3, 1, x)
        for x in list(range(33, 300, 2))
        + [1224961663, 2081751768559, 34991, 1762026777323, 53901541897811]
    ]
    cases += [(3, -1, 5), (3, -1, 7), (3, -1, 17), (3, -1, 55), (5, 1, 13), (5, 1, 27)]
    for d, b, x in cases:
        z, a = step(x, d, b)
        delta = 19 - 10 * a
        for B in sorted({0, 1, 5, H(z, 16), H(z, 16) + 11}):
            fx = profile(x, B + a, d, b)
            fz = profile(z, B, d, b)
            require(fx == max(0, delta + fz), 'fx == max(0, delta + fz)')
            if d == 3:
                require(
                    x**10 << fx > z**10 << fz + 3, 'x ** 10 << fx > z ** 10 << fz + 3'
                )
            out['tests'] += 1
        if d == 3 and b == 1 and (x in [1224961663, 2081751768559]):
            native = profile(x, H(x, 16))
            extended = profile(x, H(z, 16) + a)
            require(extended > native, 'extended > native')
            out['reset_failures'].append(
                dict(
                    x=x,
                    z=z,
                    a=a,
                    Hx=H(x, 16),
                    carried_budget=H(z, 16) + a,
                    overhang=H(z, 16) + a - H(x, 16),
                    native_profile=native,
                    carried_profile=extended,
                    lost_profile=extended - native,
                )
            )
    for j in range(5):
        B = H(5, 16) + 3 * j
        F = profile(5, B, 3, -1)
        require(F == 105 + 8 * j, 'F == 105 + 8 * j')
        out['native'].append(dict(x=5, budget=B, profile=F, turns=j))
    out['cap_failures'] = []
    for x, expected in [
        (1224961663, (74324131, 147837905)),
        (2081751768559, (16652760029363, 27196678661926)),
    ]:
        z, a = step(x)
        require(a == 1, 'one-letter smaller predecessor')
        lx, lz = profile(x, H(x, 16)), profile(z, H(z, 16))
        mx = iroot(((1 << (8 * (lx + 3))) - 1) // x**15, 225)
        mz = iroot(((1 << (8 * (lz + 12))) - 1) // z**15, 225)
        require((mx, mz) == expected and mz > mx, 'shifted-gain cap transfer is false')
        out['cap_failures'].append(dict(x=x, z=z, Mx=mx, Mz=mz))
    return out
