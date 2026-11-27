"""Exact shortest normalized-carry layers; finite exploratory evidence only."""

from array import array
from fractions import Fraction
from itertools import product


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def layer(previous, odd_count):
    modulus = 3**odd_count
    inf = 2**30
    answer = array("I", [inf]) * modulus
    inv_two = (modulus + 1) // 2
    for q, length in enumerate(previous):
        if length == inf:
            continue
        image = (3 * q + 1) * inv_two % modulus
        answer[image] = min(answer[image], length + 1)
    # Even extension traverses the entire unit group in one directed cycle.
    # Two passes propagate every seed past the arbitrary starting cut.
    q = 1
    for _ in range(4 * (modulus // 3)):
        image = q * inv_two % modulus
        answer[image] = min(answer[image], answer[q] + 1)
        q = image
    need(q == 1, "zero-edge cycle did not close")
    return answer


def carry(word):
    numerator = 0
    odds = 0
    for t, bit in enumerate(word):
        if bit == "1":
            numerator = 3 * numerator + 2**t
            odds += 1
    return odds, numerator


def recover(layers, odd_count, q):
    backwards = []
    while odd_count:
        modulus = 3**odd_count
        length = layers[odd_count][q]
        before_zero = 2 * q % modulus
        if layers[odd_count][before_zero] + 1 == length:
            backwards.append("0")
            q = before_zero
            continue
        before_one = (2 * q - 1) % modulus
        need(before_one % 3 == 0, "no odd predecessor")
        before_one //= 3
        need(layers[odd_count - 1][before_one] + 1 == length,
             "odd predecessor does not attain the minimum")
        backwards.append("1")
        odd_count -= 1
        q = before_one
    need(q == 0, "reconstruction missed the empty word")
    return "".join(reversed(backwards))


def brute_check(layers):
    best = {}
    for length in range(14):
        for bits in product("01", repeat=length):
            word = "".join(bits)
            o, c = carry(word)
            if o > 6:
                continue
            modulus = 3**o
            q = c * pow(2, -length, modulus) % modulus if o else 0
            best.setdefault((o, q), length)
    for (o, q), length in best.items():
        need(layers[o][q] == length, f"brute mismatch {o}, {q}")
    for o in range(7):
        for q, length in enumerate(layers[o]):
            if length <= 13:
                need(best[(o, q)] == length, "missing short word")
    return len(best)


def run(bound=13):
    layers = [array("I", [0])]
    rows = []
    for o in range(1, bound + 1):
        layers.append(layer(layers[-1], o))
        modulus = 3**o
        raw, length, q = min(
            (q << layers[o][q], layers[o][q], q)
            for q in range(1, modulus) if q % 3
        )
        word = recover(layers, o, q)
        oo, c = carry(word)
        need(oo == o and len(word) == length, "bad word reconstruction")
        need((raw - c) % modulus == 0, "full source conductor fails")
        source = (raw - c) // modulus
        need(source > 0, "nonpositive source")
        x = source
        for bit in word:
            need(x % 2 == int(bit), "actual parity fails")
            x = (3*x+1)//2 if x % 2 else x//2
        need(x == q, "endpoint fails")
        value = Fraction(raw, modulus)
        if rows:
            old = Fraction(rows[-1]["B"])
            need(value > old, "height envelope not strictly increasing")
        row = dict(o=o, q=q, length=length, source=source, word=word,
                   B=str(value),
                   increment=str(value-Fraction(rows[-1]["B"])) if rows else None)
        rows.append(row)
    checks = brute_check(layers)
    result = dict(layers=rows, independent_short_word_states=checks,
                  scope="Finite exact layers only; no escape estimate proved.")
    return result
