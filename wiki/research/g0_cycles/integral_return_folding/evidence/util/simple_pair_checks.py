"""Exact ordinary examples for the repaired, explicitly nonuniform segment bound."""


from closure_calculus import require, literal


def main():
    counts = {"expanding": 0, "contracting": 0}
    max_bits = 0
    for p in range(1, 7):
        for q in range(1, 7):
            k, a = 2 * p + 3 * q, 3 * p + 5 * q
            m, d = 3**k, 2**a
            c = 11 * 8**p * (32**q - 27**q) // 5
            for j in range(1, 9):
                dj, mj = d**j, m**j
                cj = c * sum(m**t * d ** (j - 1 - t) for t in range(j))
                residue = (-cj * pow(mj, -1, dj)) % dj
                for lift in (1, 100):
                    u = residue + lift * dj
                    up = (mj * u + cj) // dj
                    require(mj * u + cj == dj * up, "integer endpoint")
                    require(u >= 10 and up >= 10, "height domain")
                    z, zp = (m - d) * u + c, (m - d) * up + c
                    require(z % dj == 0 and zp % mj == 0, "dual pins")
                    require(up**7 < 2**7 * u**9, "repaired height bound")
                    require(2 ** (7 * (j * k - 2)) < u**12, "repaired count bound")
                    word = literal(("A" * p + "B" * q) * j)
                    x = 4 * u - 5
                    for bit in word:
                        require(x > 0 and x % 2 == int(bit), "literal ordinary path")
                        x = (3 * x + 1) // 2 if bit == "1" else x // 2
                    require(x == 4 * up - 5, "literal endpoint")
                    counts["expanding" if m > d else "contracting"] += 1
                    max_bits = max(max_bits, len(word))
    result = {"examples": counts, "maximum_shortcut_length": max_bits,
              "parameters": {"p": [1, 6], "q": [1, 6], "j": [1, 8], "lifts": [1, 100]}}
    return result
