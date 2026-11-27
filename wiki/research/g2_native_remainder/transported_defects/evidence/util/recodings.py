"""First test of one-symbol-anticipating, state-dependent native recoding.

For a source class c0,c1, W_i=alpha*z_i+beta[s_i].  The output block
deposit for transition ab is alpha*c_a+128*beta_b-243*beta_a.
All four output deposits must be those of actual seven-letter five-one
words. Integrality is checked over complete needed past/future cylinders.
This is not a classification of general transducers or variable clocks.
"""

from fractions import Fraction as F
from itertools import combinations, product


def val(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


words = {}
for zeros in combinations(range(7), 2):
    word = "".join(("0" if t in zeros else "1" for t in range(7)))
    E = 0
    for t, b in enumerate(word):
        E = 3 * E if b == "1" else E + 2**t
    if E in words:
        raise AssertionError("duplicate deposit")
    words[E] = word


def source_residues(c, g, k2, k3):
    M2, M3 = (128**k2, 243**k3)
    M = M2 * M3
    out = []
    for fw in product([0, 1], repeat=k2):
        z2 = 0
        for s in reversed(fw):
            z2 = (128 * z2 - c[s]) * pow(243, -1, M2) % M2
        for bw in product([0, 1], repeat=k3):
            z3 = 0
            for s in bw:
                z3 = (243 * z3 + c[s]) * pow(128, -1, M3) % M3
            z = (z2 * M3 * pow(M3, -1, M2) + z3 * M2 * pow(M2, -1, M3)) % M
            out.append((fw[0], z))
    return (out, M)


def search(c):
    accepted = []
    tested = 0
    cache = {}
    for e00, e01, e10 in product(words, repeat=3):
        e11 = e10 - e00 + e01
        if e11 not in words:
            continue
        delta = F(e00 - e01, 128)
        alpha = (e00 - e10 + 243 * delta) / (c[0] - c[1])
        if not 0 < alpha < 1:
            continue
        beta0 = (alpha * c[0] - e00) / 115
        beta = (beta0, beta0 - delta)
        denoms = [alpha.denominator] + [x.denominator for x in beta]
        if any((d // (2 ** val(d, 2) * 3 ** val(d, 3)) != 1 for d in denoms)):
            continue
        k2 = max(1, max(((val(d, 2) + 6) // 7 for d in denoms)))
        k3 = max(((val(d, 3) + 4) // 5 for d in denoms))
        g = k3
        if alpha * F(243, 128) ** g >= 1:
            continue
        if (k2, k3) not in cache:
            cache[k2, k3] = source_residues(c, g, k2, k3)
        residues, M = cache[k2, k3]
        tested += 1
        if (alpha * M).denominator != 1 or any(
            ((alpha * z + beta[s]).denominator != 1 for s, z in residues)
        ):
            continue
        es = [[e00, e01], [e10, e11]]
        for a, b in product([0, 1], repeat=2):
            if alpha * c[a] + 128 * beta[b] - 243 * beta[a] != es[a][b]:
                raise AssertionError("deposit compatibility")
        accepted.append(
            dict(
                alpha=str(alpha),
                beta=list(map(str, beta)),
                delay=g,
                words=[[words[e] for e in row] for row in es],
                genuinely_state_dependent=beta[0] != beta[1],
                growth_relative_to_initial=str(alpha * F(243, 128) ** g),
            )
        )
    accepted.sort(key=lambda row: F(row["growth_relative_to_initial"]))
    return dict(
        input_deposits=c,
        tested_candidates=tested,
        accepted_count=len(accepted),
        accepted=accepted,
    )


def run():
    results = [search([172, 136]), search([324, 307])]
    fixtures = []
    transition = [["0111110", "0111011"], ["1110110", "1110011"]]
    for source, code in [
        (463964, "01"),
        (572072, "100"),
        (42663920682412258583204444, "000011101000"),
    ]:
        z = source
        values = []
        for digit in code:
            si = int(digit)
            W = F(17 * z - 60 + 20 * si, 32)
            if W.denominator != 1 or W < 2:
                raise AssertionError("recoding guard")
            values.append(int(W))
            native = ""
            for _ in range(7):
                native += "1" if z % 2 == 0 else "0"
                z = 3 * z // 2 if z % 2 == 0 else (z + 1) // 2
            if native != ["1101110", "1110110"][si]:
                raise AssertionError("source word")
        for i in range(len(values) - 1):
            W = values[i]
            native = ""
            for _ in range(7):
                native += "1" if W % 2 == 0 else "0"
                W = 3 * W // 2 if W % 2 == 0 else (W + 1) // 2
            if (
                native != transition[int(code[i])][int(code[i + 1])]
                or W != values[i + 1]
            ):
                raise AssertionError("literal recoding")
        if not 2 <= values[0] < source:
            raise AssertionError("initial payment")
        fixtures.append(
            dict(source=source, code=code, output=values[0], block_values=values)
        )
    return dict(searches=results, fixtures=fixtures)
