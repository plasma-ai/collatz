"""Complete finite raw-macro grammars followed by a full canonical O tail."""

from .common import T, check, macros, rank, val


def exclude(n, depth, expected_any, expected_odd):
    threshold = rank(n)
    nu_max = 0
    while 2 ** (nu_max + 2) < threshold:
        nu_max += 1
    orbit = [n]
    first_any = None
    while True:
        x = T(orbit[-1])
        orbit.append(x)
        check(len(orbit) <= 1000, "forward window completed within declared cap")
        if rank(x) < threshold:
            if first_any is None:
                first_any = len(orbit) - 1
            if x % 2:
                break
    check((first_any, len(orbit) - 1) == (expected_any, expected_odd),
          "exact first all-state and odd-state rank payments")
    visited, memo = 0, {}

    def dfs(x, remaining):
        nonlocal visited
        visited += 1
        check(visited <= 2_000_000, "finite grammar cap not exhausted")
        if rank(x) < threshold:
            tail = (1,) * val(x + 1)
            endpoint = macros(x, tail)
            check(endpoint is not None and rank(endpoint) == endpoint + 1,
                  "canonical tail costs its actual odd steps")
            return tail
        if remaining == 0 or x % 3 == 0:
            return None
        key = x, remaining
        if key in memo:
            return memo[key]
        a = 1
        power = 2 ** (remaining - 1 + nu_max)
        bound = threshold * 3 ** (remaining + nu_max)
        while ((x << a) + 2) * power < bound:
            numerator = (x << a) - 1
            if numerator % 3 == 0:
                answer = dfs(numerator // 3, remaining - 1)
                if answer is not None:
                    memo[key] = (a,) + answer
                    return memo[key]
            a += 1
        memo[key] = None
        return None

    targets = []
    check(n % 3 == 0, "initial source has no odd inverse macro")
    for t, z in enumerate(orbit[:-1]):
        if t == 0 or z % 2 == 0:
            continue
        targets.append(t)
        check(dfs(z, depth) is None, "no payment in the complete declared grammar")
    return dict(n=n, depth=depth, first_any=first_any,
                first_odd=len(orbit) - 1, targets=targets, visited=visited)
