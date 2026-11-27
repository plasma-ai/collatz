"""Exact finite examples; the universal argument is in the owning proof."""


def run(check):
    from itertools import product
    import random

    rng = random.Random(5343)
    U = "10110110"
    W = "10110110110"

    def C(n):
        return (3 * n + 1) // 2 if n & 1 else n // 2

    def parity_prefix(r, s):
        out = []
        for _ in range(s):
            out.append(str(r % 2))
            r = C(r)
        return "".join(out)

    def terras(word):
        gamma = 0
        a = 0
        for i, c in enumerate(word):
            if c == "1":
                gamma = 3 * gamma + (1 << i)
                a += 1
        m = len(word)
        Q = 3**a
        r = -gamma * pow(Q, -1, 1 << m) % (1 << m)
        check((Q * r + gamma) % (1 << m) == 0, "integral Terras endpoint")
        c = (Q * r + gamma) // (1 << m)
        check(0 <= c < Q, "canonical endpoint interval")
        return (m, a, gamma, r, c)

    def deviation(bits, H=3):
        if len(bits) < H:
            return 0
        total = len(bits) - H + 1
        counts = {"".join(w): 0 for w in product("01", repeat=H)}
        for j in range(total):
            counts[bits[j : j + H]] += 1
        return max((abs(v / total - 2 ** (-H)) for v in counts.values()))

    for blocks in product((U, W), repeat=5):
        _, _, _, r, _ = terras("".join(blocks))
        check(r % 256 == 249, "fixed U/W low-byte obstruction")
    records = []
    for suffix in ("1100", "10111", "001"):
        s = len(suffix)
        r0 = int(suffix, 2)
        zeta = parity_prefix(r0, s)
        check(terras(zeta)[3] == r0, "arbitrary low-word prefix bijection")
        for k in (30, 120, 480):
            gain = []
            dev = []
            failures = []
            for rep in range(8):
                blocks = [W if rng.randrange(10) < 7 else U for _ in range(k)]
                sigma = zeta + "".join(blocks)
                m, a, gamma, r, c = terras(sigma)
                Q = 3**a
                check(r % (1 << s) == r0, "source low word")
                K = 2
                tau = 2
                Delta = 8
                np = 2 * m + s + Delta
                F = np - K - s
                v = rng.randrange(1 << F)
                rho = (r0 - c) * pow(Q, -1, 1 << s) % (1 << s)
                t = tau * (1 << np - K) + (1 << s) * v + rho
                x0 = r + (1 << m) * t
                x1 = c + Q * t
                check(t >= 1 << m, "positive large seed")
                check(bin(x0).startswith("0b10"), "fixed actual leading prefix")
                check(x0 % (1 << s) == x1 % (1 << s) == r0, "common exact low word")
                z = x0
                for bit in sigma:
                    check(z > 0 and z % 2 == int(bit), "actual prescribed parity")
                    z = C(z)
                check(z == x1, "actual finite shortcut endpoint")
                L0 = x0.bit_length() - 1
                L1 = x1.bit_length() - 1
                gain.append(L1 - L0)
                mid = format(r, f"0{m}b")[:-s]
                dev.append(deviation(mid))
                prefix_value = lambda n: (
                    (n.bit_length() - 1) * (1 + int(bin(n)[3] == "1"))
                )
                terminal_value = lambda n: (n.bit_length() - 1) * (1 + n % 2)
                if L1 > L0:
                    check(
                        prefix_value(x0) < prefix_value(x1), "prefix transport repaired"
                    )
                    check(
                        terminal_value(x0) < terminal_value(x1),
                        "terminal transport repaired",
                    )
                    failures.append(rep)
                smallF = 5
                vals = {
                    (c + Q * (tau * (1 << smallF + s) + (1 << s) * j + rho) >> s)
                    % (1 << smallF)
                    for j in range(1 << smallF)
                }
                check(len(vals) == 1 << smallF, "low-piece permutation")
            records.append(
                {
                    "suffix": suffix,
                    "parity_prefix": zeta,
                    "blocks": k,
                    "length_gains": gain,
                    "three_bit_deviations": dev,
                    "growth_comparisons_refute_both_countermodels": len(failures),
                }
            )
    for pre in ("", "0000", "10101", "0011"):
        for post in ("", U, W + U):
            w1 = pre + U + W + post
            w2 = pre + W + U + post
            m, _, _, r1, _ = terras(w1)
            r2 = terras(w2)[3]
            expected = -(1 << len(pre) + 9) * pow(3, -(pre.count("1") + 7), 1 << m)
            check((r1 - r2 - expected) % (1 << m) == 0, "swap translation identity")
    report = {
        "fixed_UW_low_byte": 249,
        "matched_arithmetic": records,
        "swap_checks": 12,
    }
