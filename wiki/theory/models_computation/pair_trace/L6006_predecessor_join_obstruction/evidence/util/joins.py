"""Exact first tests of fixed-count and asynchronous predecessor joins."""



def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def step(x, a, c):
    return (a*x+c)//2 if x & 1 else x//2


def orbit(m, horizon, a, c):
    x, odds = m, 0
    rows = [(x, odds)]
    for _ in range(horizon):
        odds += x & 1
        x = step(x, a, c)
        rows.append((x, odds))
    return rows


def complete_states(m, a, c, guard=10000):
    rows, seen, x, odds = [], set(), m, 0
    while x not in seen:
        require(len(rows) < guard, "complete-state guard reached")
        seen.add(x)
        rows.append((x, odds))
        odds += x & 1
        x = step(x, a, c)
    return rows


def one_case(m, a=3, c=1):
    rows = complete_states(m, a, c)
    smaller = {n: complete_states(n, a, c) for n in range(1, m)}
    lookup = {}
    for n, ys in smaller.items():
        for s, (y, odd) in enumerate(ys):
            lookup.setdefault(y, (n, s, odd))
    first = next(((t, x, odd, *lookup[x]) for t, (x, odd) in enumerate(rows)
                  if x in lookup), None)
    descent = next((t for t, (x, _) in enumerate(rows) if x < m), None)
    return {"start": m, "a": a, "c": c, "first_descent": descent,
            "first_asynchronous_join": first}


def run_checks():
    cases = [one_case(m) for m in (27, 31, 47, 251)]
    cases.extend((one_case(5, 3, -1), one_case(5, 5, 1)))
    require([r["first_asynchronous_join"] for r in cases[:4]] ==
            [(59, 23, 37, 15, 1, 1), (0, 31, 0, 27, 3, 2),
             (0, 47, 0, 27, 4, 3), (0, 251, 0, 27, 27, 19)],
            "asynchronous join anchors")
    require(all(r["first_asynchronous_join"] is None for r in cases[4:]),
            "actual controls have no lower predecessor anywhere")
    # Prove there is no same-time, same-odd-count join from any n<27,
    # at ANY horizon, by a complete finite prefix plus period-two tails.
    horizon = 100
    target = orbit(27, horizon, 3, 1)
    smaller = {n: orbit(n, horizon, 3, 1) for n in range(1, 27)}
    require(target[-1][0] in (1, 2), "27 has entered its period-two tail")
    for n, ys in smaller.items():
        require(ys[-1][0] in (1, 2), "lower seed has entered its tail")
        require(all(target[t] != ys[t] for t in range(horizon+1)),
                f"unexpected rigid join for {n}")
        if target[-1][0] == ys[-1][0]:
            require(target[-1][1] != ys[-1][1], "nonzero invariant count gap")
        # Otherwise the two tails remain in opposite phases forever.
    report = {"join_cases": cases, "rigid_27": {
        "checked_through": horizon, "lower_seeds": [1, 26],
        "same_time_same_count_join": "none at any horizon",
        "tail_justification": "same phase preserves nonzero count gap; opposite phase never merges"}}
    return report
