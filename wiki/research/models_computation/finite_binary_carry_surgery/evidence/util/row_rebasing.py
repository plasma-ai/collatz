"""First test of source-row-lattice-compatible sparse re-pairings."""

from __future__ import annotations

from collections.abc import Sequence

from .coefficient_transport import coefficient_step, dot
from .correction_costs import costs
from .selection_probe import orbit, require


def residue_weights(source: list[int]) -> tuple[int, list[int]]:
    """Compute the full row-lattice modulus and its cyclic residue weights."""
    q = [n % 2 for n in source]
    p = len(q)
    k = sum(q)
    d = 2**p - 3**k
    require(d > 0 and d % 2 and d % 3, 'positive primitive type divisor')
    if d == 1:
        return (d, [0] * p)
    inv2 = pow(2, -1, d)
    w = [1]
    for e in q[:-1]:
        w.append((1 + 2 * e) * inv2 * w[-1] % d)
    require((1 + 2 * q[-1]) * inv2 * w[-1] % d == 1, 'residue closes on source')
    return (d, w)


def possible_states(
    s: int, source: list[int], target: list[int], cap: int
) -> tuple[int, list[int], list[dict[int, tuple[int, int, int, int, int]]]]:
    """Enumerate every allowed sparse certificate at each supplied output phase."""
    d, w = residue_weights(source)
    phases = [{} for n in target]
    for i, x in enumerate(source):
        for j, z in enumerate(source):
            a, power = (0, 1)
            while power * z < x + cap * s:
                base = x - power * z
                tau = (w[i] - power * w[j]) % d
                for t, y in enumerate(target):
                    c, rem = divmod(y - base, s)
                    if rem or abs(c) > cap:
                        continue
                    witness = (abs(c), i, j, a, c)
                    old = phases[t].get(tau)
                    if old is None or witness < old:
                        phases[t][tau] = witness
                a += 1
                power *= 3
    return (d, w, phases)


def lifted_cycles(
    s: int, start: int, target_start: int, cap: int = 64
) -> dict[str, object]:
    """Test all windings in the finite graph of output phases and full residues."""
    source = orbit(s, start)
    target = orbit(s, target_start)
    d, w, phases = possible_states(s, source, target, cap)
    inv2 = pow(2, -1, d) if d > 1 else 0
    done = set()
    cycles = []
    for i, states in enumerate(phases):
        for tau in states:
            seed = (i, tau)
            if seed in done:
                continue
            state = seed
            path = []
            index = {}
            while state not in done and state not in index:
                j, r = state
                if r not in phases[j]:
                    break
                index[state] = len(path)
                path.append(state)
                rp = (1 + 2 * (target[j] % 2)) * inv2 * r % d
                state = ((j + 1) % len(target), rp)
            if state in index:
                cycle = path[index[state] :]
                require(len(cycle) % len(target) == 0, 'integer output winding')
                cost = max((phases[j][r][0] for j, r in cycle))
                cycles.append(
                    {
                        'bound': cost,
                        'winding': len(cycle) // len(target),
                        'tau': cycle[0][1],
                        'states': cycle,
                    }
                )
            done.update(path)
    cycles.sort(key=lambda x: (x['bound'], x['winding'], x['tau']))
    q = [n % 2 for n in source]
    checks = 0
    for t, states in enumerate(phases):
        for tau, (_, i, j, a, c) in states.items():
            v = [0] * len(source)
            v[i] += 1
            v[j] -= 3**a
            require(
                dot(source, v) + c * s == target[t], 'literal sparse representation'
            )
            require(dot(w, v) % d == tau, 'row-lattice class')
            e = target[t] % 2
            vp = coefficient_step(q, v, e)
            require(dot(w, vp) % d == (1 + 2 * e) * inv2 * tau % d, 'class transport')
            checks += 1
    return {
        's': s,
        'source': start,
        'target': target_start,
        'cap': cap,
        'D': d,
        'states': sum(map(len, phases)),
        'checks': checks,
        'cycles_count': len(cycles),
        'best': cycles[:3],
    }


def solve_rows(q: Sequence[int], delta: Sequence[int]) -> list[int]:
    """Solve the cyclic row-replacement equation over the integers exactly."""
    aa, nn, dd = (1, 0, 1)
    for i in reversed(range(len(q))):
        a = 1 + 2 * q[i]
        aa, nn, dd = (a * aa, a * nn + dd * delta[i], 2 * dd)
    u, rem = divmod(nn, dd - aa)
    require(rem == 0, 'whole divisor for row rebase')
    eta = [0] * len(q)
    eta[-1] = u
    current = u
    for i in reversed(range(len(q))):
        previous, rem = divmod((1 + 2 * q[i]) * current + delta[i], 2)
        require(rem == 0, 'integer row replacement coefficients')
        if i:
            eta[i - 1] = previous
        current = previous
    require(current == u, 'cyclic row coefficients')
    require(
        all(
            2 * eta[i - 1] - (1 + 2 * q[i]) * eta[i] == delta[i] for i in range(len(q))
        ),
        'exact cyclic row equation',
    )
    return eta


def canonical_winding(
    s: int, start: int, target_start: int, limit: int = 1000000
) -> dict[str, object]:
    """Verify every row rewrite and height cap of a complete canonical lift."""
    source = orbit(s, start)
    q = [n % 2 for n in source]
    target = orbit(s, target_start)
    d, w = residue_weights(source)
    _, x, z, a, c = costs(s, source, 64, False)[target_start]
    initial_tau = (w[source.index(x)] - 3**a * w[source.index(z)]) % d
    inv2 = pow(2, -1, d)
    multiplier = pow(3, sum(n % 2 for n in target), d) * pow(inv2, len(target), d) % d
    tau = initial_tau
    order = None
    for j in range(1, limit + 1):
        tau = tau * multiplier % d
        if tau == initial_tau:
            order = j
            break
    require(order is not None, 'declared winding fixture within exact search cap')
    tau = initial_tau
    y = target_start
    c, rem = divmod(y - source[0] * tau, s)
    require(rem == 0, 'initial canonical integer correction')
    first_c = c
    max_c = abs(c)
    max_tau = tau
    max_eta = 0
    for _t in range(order * len(target)):
        e = y % 2
        yp = (3 * y + s) // 2 if e else y // 2
        require(0 < yp < max(source), 'every complete-height output cap')
        v = [tau] + [0] * (len(source) - 1)
        raw = coefficient_step(q, v, e)
        rawc_num = (1 + 2 * e) * c + e - dot(q, v)
        require(rawc_num % 2 == 0, 'raw scalar integer')
        rawc = rawc_num // 2
        taup = (1 + 2 * e) * inv2 * tau % d
        new = [taup] + [0] * (len(source) - 1)
        cp, rem = divmod(yp - source[0] * taup, s)
        require(rem == 0, 'canonical scalar integer')
        eta = solve_rows(q, [a - b for a, b in zip(new, raw)])
        require(cp - rawc == -dot(q, eta), 'unchanged unit injection in rebase')
        max_eta = max(max_eta, max(map(abs, eta)))
        max_c = max(max_c, abs(cp))
        max_tau = max(max_tau, taup)
        y, tau, c = (yp, taup, cp)
    require(
        (y, tau, c) == (target_start, initial_tau, first_c), 'complete lifted closure'
    )
    return {
        's': s,
        'source': start,
        'target': target_start,
        'D': d,
        'winding': order,
        'steps': order * len(target),
        'initial_tau': initial_tau,
        'max_scalar_correction': max_c,
        'max_coefficient': max_tau,
        'max_row_rebase_coefficient': max_eta,
    }


def proportional_multirow() -> dict[str, object]:
    """Check the bounded multirow repair of the native offset-thirteen fixture."""
    s = 13
    source = orbit(s, 131)
    q = [n % 2 for n in source]
    _, x, z, a, c = costs(s, source, 64, False)[227]
    v = [0] * len(source)
    v[source.index(x)] += 1
    v[source.index(z)] -= 3**a
    initial = (v[:], c)
    y = 227
    labels = []
    max_norm = 0
    max_c = abs(c)
    for _j in range(len(source)):
        labels.append(y)
        e = y % 2
        cn = (1 + 2 * e) * c + e - dot(q, v)
        require(cn % 2 == 0, 'proportional scalar integer')
        v, c = (coefficient_step(q, v, e), cn // 2)
        y = (3 * y + s) // 2 if e else y // 2
        require(
            y == dot(source, v) + c * s and 0 < y < max(source), 'full literal height'
        )
        max_norm = max(max_norm, sum(map(abs, v)))
        max_c = max(max_c, abs(c))
    require((v, c) == initial and y == 227, 'proportional multirow full return')
    return {
        's': s,
        'source': 131,
        'target': 227,
        'steps': len(source),
        'labels': labels,
        'seed': {'x': x, 'z': z, 'a': a, 'c': initial[1]},
        'max_norm': max_norm,
        'max_correction': max_c,
    }


def coefficient_return_counterexample() -> dict[str, object]:
    """Replay an actual capped path whose coefficients return but label does not."""
    s = 13
    source = orbit(s, 131)
    q = [n % 2 for n in source]
    _, x, z, a, c = costs(s, source, 64, False)[198]
    v = [0] * len(source)
    v[source.index(x)] += 1
    v[source.index(z)] -= 3**a
    initial = (v[:], c)
    y = 198
    labels = []
    word = []
    for _j in range(len(source)):
        labels.append(y)
        e = y % 2
        word.append(e)
        cn = (1 + 2 * e) * c + e - dot(q, v)
        require(cn % 2 == 0, 'counterexample actual parity correction')
        v, c = (coefficient_step(q, v, e), cn // 2)
        y = (3 * y + s) // 2 if e else y // 2
        require(
            y == dot(source, v) + c * s and 0 < y < max(source),
            'counterexample full cap',
        )
    require(
        sum(word) == sum(q) and v == initial[0], 'actual source-type coefficient return'
    )
    require(
        y == 211 and c - initial[1] == 1,
        'coefficient return does not close actual label',
    )
    return {
        's': s,
        'source': 131,
        'start': 198,
        'end': y,
        'labels': labels,
        'word': word,
        'seed': {'x': x, 'z': z, 'a': a, 'c': initial[1]},
        'scalar_change': 1,
        'minimum': min([*labels, y]),
        'maximum': max([*labels, y]),
    }
