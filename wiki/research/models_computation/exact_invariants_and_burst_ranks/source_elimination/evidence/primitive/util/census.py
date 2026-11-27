"""Complete finite canonical-source domains; no inverse-depth truncation."""

from .common import T, check, fwd, rank


def canonical_sources(n):
    return (p for p in range(1, n, 2) if p % 3 != 2)


def window(n):
    values = [n]
    for _ in range(26):
        values.append(T(values[-1]))
    times = {x: t for t, x in enumerate(values)}
    check(len(times) == 27, "the original window has no repeated state")
    done = {1, 2}
    found = {}
    tested = 0
    maximum_trail = 0
    for p in canonical_sources(n):
        tested += 1
        check(rank(p) == p + 1 < n + 1, "entire canonical smaller-rank domain")
        trail, local = [], set()
        x = p
        while x not in done:
            check(
                x not in local and len(trail) < 100000,
                "canonical orbit resolved without a new cycle or limit exhaustion",
            )
            local.add(x)
            trail.append(x)
            x = T(x)
        for t, x in enumerate(trail):
            if x in times and x not in found:
                word = "".join("O" if y % 2 else "E" for y in trail[:t])
                check(fwd(p, word) == x, "window witness replay")
                found[x] = {
                    "n_clock": times[x],
                    "p": p,
                    "p_clock": t,
                    "word": word,
                    "meeting": x,
                }
        done.update(trail)
        maximum_trail = max(maximum_trail, len(trail))
    result = {
        "tested": tested,
        "resolved_states": len(done),
        "maximum_trail": maximum_trail,
        "uncovered": [t for t, x in enumerate(values) if x not in found],
        "rows": sorted(found.values(), key=lambda row: row["n_clock"]),
    }
    return result


def all_heads(n, target):
    memo = {1: None, 2: None, target: (0, 0)}
    heads, tested = [], 0
    for p in canonical_sources(n):
        tested += 1
        x, trail, local = p, [], set()
        while x not in memo:
            check(
                x not in local and len(trail) < 100000,
                "head census resolved without a new cycle or limit exhaustion",
            )
            local.add(x)
            trail.append(x)
            x = T(x)
        value = memo[x]
        for x in reversed(trail):
            if value is not None:
                value = (value[0] + 1, value[1] + x % 2)
            memo[x] = value
        value = memo[p]
        if value is None:
            continue
        t, k = value
        x, word = p, ""
        for _ in range(t):
            word += "O" if x % 2 else "E"
            x = T(x)
        check(x == target and word.count("O") == k, "canonical head replay")
        heads.append(
            {
                "p": p,
                "clock": t,
                "odd": k,
                "word": word,
                "rank": rank(p),
                "initial_odd": len(word) - len(word.lstrip("O")),
                "quotient_steps": sum(
                    ch == "O" and (j == 0 or word[j - 1] == "E")
                    for j, ch in enumerate(word)
                ),
            }
        )
    return {"tested": tested, "resolved_states": len(memo), "heads": heads}
