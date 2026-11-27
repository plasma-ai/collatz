"""Exact finite examples; the universal argument is in the owning proof."""


def run(check):

    def L(n):
        return n.bit_length() - 1

    def state(m):
        return tuple((L(3 * m + c) - L(m) for c in range(3)))

    def step(s, bit):
        a, b, c = s
        return (a, a, b) if bit == 0 else (b, c, c)

    states = {(1, 1, 1), (1, 1, 2), (1, 2, 2), (2, 2, 2)}
    witnesses = {}
    for m in range(1, 65537):
        s = state(m)
        check(s in states, "four exact length states")
        witnesses.setdefault("".join(map(str, s)), m)
        for bit in (0, 1):
            check(state(2 * m + bit) == step(s, bit), "exact length-state recurrence")
            if bit == 1:
                check(
                    L(3 * m + 2) - L(2 * m + 1) == s[2] - 1, "odd counter slack offset"
                )
    for k in range(1, 40):
        n = ((1 << k + 2) - (-1) ** k) // 3
        target = (3 * n + 1) // 2
        check(
            n % 2 == 1 and L(n) == k and (L(target) == k + 1),
            "plateau-clock failure family",
        )
        check(max(k, L(n)) - max(k, L(target)) == -1, "exact failure slack")
    report = {
        "checked_m": 65536,
        "initial_state": list(state(1)),
        "first_witnesses": witnesses,
        "transitions": {
            "".join(map(str, s)): [list(step(s, b)) for b in (0, 1)]
            for s in sorted(states)
        },
        "plateau_family_checks": 39,
    }
