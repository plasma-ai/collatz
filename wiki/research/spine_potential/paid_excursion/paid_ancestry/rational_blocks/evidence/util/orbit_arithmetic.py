"""Exact reflection, anchor, interval and repetition-identity checks."""

from fractions import Fraction
from itertools import product
from random import Random

from hankel_paid import need, original, replay


def residue(word):
    modulus = 8 ** len(word)
    return -sum(e * 8**j * pow(9, -j-1, modulus)
                for j, e in enumerate(word)) % modulus


def run():
    rng = Random(1)
    symmetry = 0
    for length in range(1, 13):
        for _ in range(50):
            word = [rng.randint(0, 1) for _ in range(length)]
            need((residue(word) + residue([1-e for e in word])) % 8**length
                 == 8**length-1, "native reflection residue")
            symmetry += 1

    anchors = 0
    for source in (5545023, 891711488, 15872, 7017920, 13256071):
        v = source
        word = []
        while v % 8 in (0, 7):
            e = (-9*v) % 8
            word.append(e)
            v = (9*v+e)//8
        states = replay(source, word, 9, 8, 0)
        for n, e in enumerate(word):
            v = states[n]
            need((v+e) % 8 == 0 and (states[n+1]+e) % 9 == 0
                 and (v+e)//8 == (states[n+1]+e)//9, "integer anchor")
            if n:
                need(v % 9 == -word[n-1] % 9 and v*(v+1) % 72 == 0,
                     "past residue and product divisor")
            anchors += 1
        for n in range(1, len(word)):
            for k in range(1, min(n, len(word)-n)+1):
                if 72**k <= states[n]:
                    continue
                future = residue(word[n:n+k])
                past = sum(9**(i-1)*pow(8, -i, 9**k)*word[n-i]
                           for i in range(1, k+1)) % 9**k
                value = (future*9**k*pow(9**k, -1, 8**k)
                         + past*8**k*pow(8**k, -1, 9**k)) % 72**k
                need(value == states[n], "two-sided actual integer CRT")
                anchors += 1

    intervals = 0
    for numerator in range(57):
        s = Fraction(numerator, 64)
        need([i for i in range(-3, 4) if s-1 < i < s+Fraction(9, 8)]
             == [0, 1], "translated half-open interval carries")
        intervals += 1
    for numerator in range(64):
        s = Fraction(numerator, 64)
        length = Fraction(2, 17)-Fraction(1, 10**6)
        carries = [i for i in range(-3, 4) if s-8*length <= i <= s+9*length]
        need(len(carries) <= 2 and
             (len(carries) < 2 or carries[1]-carries[0] == 1),
             "span below two consecutive carries")
        intervals += 1
    for length in range(1, 11):
        need(len({residue(word) for word in product((0, 1), repeat=length)})
             == 2**length, "full binary admission cardinality")

    rng = Random(7)
    for _ in range(300):
        a, b = rng.randint(0, 6), rng.randint(1, 6)
        precision = a+3*b+12
        prefix = [rng.randint(0, 1) for _ in range(a)]
        period = [rng.randint(0, 1) for _ in range(b)]
        tail = [rng.randint(0, 1) for _ in range(precision)]
        word = prefix+period+period+tail
        modulus = 8**precision
        beta = 8*pow(9, -1, modulus) % modulus
        value = sum(e*pow(beta, j, modulus)
                    for j, e in enumerate(word[:precision])) % modulus
        comparator = (sum(e*pow(beta, j, modulus) for j, e in enumerate(prefix))
                      + pow(beta, a, modulus)
                      * sum(e*pow(beta, j, modulus) for j, e in enumerate(period))
                      * pow(1-pow(beta, b, modulus), -1, modulus)) % modulus
        # Use one fully admitted ordinary original for both selected states.
        states = replay(original(word, 9, 8, 0), word, 9, 8, 0)
        difference = states[a]-states[a+b]
        lhs = (value-comparator) % modulus
        rhs = (9*pow(beta, a+b, modulus)*difference
               * pow(1-pow(beta, b, modulus), -1, modulus)) % modulus
        need(lhs == rhs, "periodic comparator identity")
        need(9**a*(9**b-8**b)*lhs % modulus
             == 9*8**(a+b)*difference % modulus, "cleared comparator identity")
    return {"reflection": symmetry, "anchor_crt": anchors,
            "intervals": intervals, "admission_depths": 10,
            "periodic_comparators": 300}
