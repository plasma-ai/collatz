"""Independent finite examination controls for L823 and L821.

Run: python -I -S independent.py
Also run with -O. --bad-seed deliberately supplies a false cylinder witness
and must exit nonzero, with or without -O.

Standard library only; no repository imports, network, cached input, or writes.
All exact inputs are embedded below. Full scope: 16384-bit seed identities;
16 matrix indices; 128 compressed cascade blocks; nine literal cascade blocks;
all nonempty binary words of length at most nine; and explicit negative controls.
This does not prove transcendence, the source theorem, or an infinite
membership claim. The report supplies those mathematical arguments.
"""

from fractions import Fraction
from itertools import permutations, product
import json
import sys


BITS = 16384
MATRIX = ((4, 3, 0), (1, 2, 4), (2, 2, 3))
COMPANION = (
    (0, 1, 0, 0, 0),
    (0, 0, 1, 0, 0),
    (0, 0, 0, 1, 0),
    (0, 0, 0, 0, 1),
    (1, 1, 0, 0, 0),
)
BASE = (30, 35, 41, 48, 56)
PREFIX = (1, 0, 1, 1, 0)
counts = {}
rejections = []


def require(label, condition):
    if not condition:
        raise ValueError(label)
    counts[label.split(":")[0]] = counts.get(label.split(":")[0], 0) + 1


def reject(label, operation):
    try:
        operation()
    except ValueError:
        rejections.append(label)
    else:
        raise ValueError("negative control accepted: " + label)


def inverse_word(word, bits):
    """Compose inverse branches backwards from terminal zero in Z/2^bits."""
    if bits < 1 or any(letter not in (0, 1) for letter in word):
        raise ValueError("invalid binary input or precision")
    modulus = 1 << bits
    correction_inverse = pow(modulus, -1, 3)
    x = 0
    for letter in reversed(word[:bits]):
        x *= 2
        if letter:
            x -= 1
            x += ((-x * correction_inverse) % 3) * modulus
            x //= 3
        x %= modulus
    return x


def forward_word(seed, word):
    """Validate the parity itinerary by ordinary forward integer branches."""
    x = seed
    for letter in word:
        if x % 2 != letter:
            raise ValueError("claimed residue has the wrong forward itinerary")
        x = (3 * x + 1) // 2 if letter else x // 2


def qmod(value, bits):
    modulus = 1 << bits
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def rational_inverse(word):
    value = Fraction(0)
    for letter in reversed(word):
        value = (2 * value - 1) / 3 if letter else 2 * value
    return value


def unit(power2, power3, bits):
    if power2 < 0:
        raise ValueError("negative numerator exponent in this finite control")
    if power2 >= bits:
        return 0
    modulus = 1 << bits
    return (1 << power2) * pow(3, -power3, modulus) % modulus


def schedule_word(w, n, size):
    word = []
    for j in range(len(w) - 1):
        depth = w[j + 1] - w[j]
        gap = n[j + 1] - n[j] - depth
        if min(depth, gap) <= 0:
            raise ValueError("nonpositive run or gap")
        word += [1] * min(depth, max(0, size - len(word)))
        word += [0] * min(gap, max(0, size - len(word)))
        if len(word) == size:
            return word
    raise ValueError("insufficient schedule for requested precision")


def signed_blocks(w, n, bits, absolute=False):
    """Evaluate the displayed endpoint formula, not a per-one sum."""
    result = 0
    offset_n, offset_w = (0, 0) if absolute else (n[0], w[0])
    for j in range(len(w) - 1):
        depth = w[j + 1] - w[j]
        result += unit(n[j + 1] - offset_n, w[j + 1] - offset_w, bits)
        result -= unit(n[j] + depth - offset_n, w[j + 1] - offset_w, bits)
        if n[j + 1] - offset_n >= bits:
            return result % (1 << bits)
    raise ValueError("endpoint sum has no certified cutoff")


def verify_residue(word, candidate, bits):
    if candidate % (1 << bits) != inverse_word(word, bits):
        raise ValueError("endpoint prediction differs from backward seed")


def mul(matrix, vector):
    return tuple(sum(a * b for a, b in zip(row, vector)) for row in matrix)


def transpose(matrix):
    return tuple(zip(*matrix))


def determinant(matrix):
    size = len(matrix)
    total = 0
    for perm in permutations(range(size)):
        inversions = sum(perm[i] > perm[j] for i in range(size) for j in range(i + 1, size))
        term = (-1) ** inversions
        for i in range(size):
            term *= matrix[i][perm[i]]
        total += term
    return total


def characteristic_value(matrix, x):
    return determinant(tuple(tuple((x if i == j else 0) - a for j, a in enumerate(row)) for i, row in enumerate(matrix)))


def recurrence(initial, count):
    values = list(initial)
    while len(values) < count:
        values.append(values[-4] + values[-5])
    return values


def finite_boundary(name, w, n):
    end = n[2] - n[0]
    word = schedule_word(w, n, end)
    positive = -rational_inverse(word)
    signed = sum(
        (Fraction(2 ** (n[j + 1] - n[0]), 3 ** (w[j + 1] - w[0]))
         - Fraction(2 ** (n[j] - n[0] + w[j + 1] - w[j]), 3 ** (w[j + 1] - w[0])))
        for j in range(2)
    )
    terminal = Fraction(2 ** end, 3 ** (w[2] - w[0]))
    require("boundary: rational terminal identity", positive == 1 + signed - terminal)
    reject(name + " omitted finite terminal term", lambda: require("boundary: mutation", positive == 1 + signed))


def matrix_case(name, w, n):
    word = schedule_word(w, n, BITS)
    seed = inverse_word(word, BITS)
    forward_word(seed, word)
    prediction = -1 - signed_blocks(w, n, BITS)
    verify_residue(word, prediction, BITS)
    require(name + ": backward literal seed equals endpoint telescope", True)
    carrier = signed_blocks(w, n, BITS + n[0], absolute=True)
    require(name + ": exact normalization is integral", carrier % (1 << n[0]) == 0)
    normalized = carrier // (1 << n[0]) * pow(3, w[0], 1 << BITS)
    verify_residue(word, -1 - normalized, BITS)
    require(name + ": absolute carrier normalization", True)
    reject(name + " omitted constant", lambda: verify_residue(word, prediction + 1, BITS))
    reject(name + " omitted normalization", lambda: verify_residue(word, -1 - carrier, BITS))
    prefix_seed = rational_inverse(PREFIX)
    restored = qmod(prefix_seed, BITS + len(PREFIX))
    restored += (1 << len(PREFIX)) * seed * pow(3, -sum(PREFIX), 1 << (BITS + len(PREFIX)))
    extended = list(PREFIX) + word
    verify_residue(extended, restored, BITS + len(PREFIX))
    require(name + ": arbitrary finite prefix", True)
    reject(name + " wrong prefix sign", lambda: verify_residue(extended, restored - 2 * qmod(prefix_seed, BITS + len(PREFIX)), BITS + len(PREFIX)))
    finite_boundary(name, w, n)
    return word, seed


def matrices():
    count = 128
    closed = [(2 * 7**j - 1 - 3*j, 2 * 7**j + 3*j, 2 * 7**j + 1) for j in range(count)]
    for j in range(16):
        require("matrix: closed column obeys matrix", mul(MATRIX, closed[j]) == closed[j + 1])
    reject("matrix transpose used for column evolution", lambda: require("matrix: orientation mutation", mul(transpose(MATRIX), closed[1]) == closed[2]))
    for x in (0, 1, 2, 3):
        require("matrix: reducible characteristic polynomial", characteristic_value(MATRIX, x) == (x - 7) * (x - 1)**2)
    require("matrix: positive square", all(value > 0 for column in transpose(MATRIX) for value in mul(MATRIX, column)))
    w = [q[0] for q in closed]
    n = [q[2] for q in closed]
    matrix_case("bounded", w, n)
    for j in range(16):
        require("matrix: constant gaps", n[j + 1] - n[j] - w[j + 1] + w[j] == 3)
    modulus = 1 << (BITS + n[0])
    xs = sum(unit(n[j + 1], w[j + 1], BITS + n[0]) for j in range(count - 1)) % modulus
    ys = sum(unit(n[j] + w[j + 1] - w[j], w[j + 1], BITS + n[0]) for j in range(count - 1)) % modulus
    require("matrix: dependent carriers", xs == 8 * ys % modulus and (xs - ys) % modulus != 0)

    u = (2, 3, 1)
    rank_one = tuple((value,) * 3 for value in u)
    for x in (0, 1, 2, 3):
        require("matrix: singular characteristic polynomial", characteristic_value(rank_one, x) == x*x*(x-6))
    for j in range(16):
        require("matrix: rank-one exact eigenvector", mul(rank_one, tuple(value * 6**j for value in u)) == tuple(value * 6**(j+1) for value in u))
    matrix_case("singular", [2 * 6**j for j in range(count)], [3 * 6**j for j in range(count)])
    matrix_case("dimension_one", [3**j for j in range(count)], [2 * 3**j for j in range(count)])

    signed_n = [2 * 7**j + 3 + 3*j for j in range(count)]
    signed_w = w
    original, _ = matrix_case("signed", signed_w, signed_n)
    tail, tail_seed = matrix_case("shifted", signed_w[2:], signed_n[2:])
    prefix_length = signed_n[2] - signed_n[0]
    discarded = schedule_word(signed_w, signed_n, prefix_length)
    full = schedule_word(signed_w, signed_n, prefix_length + BITS)
    require("matrix: shifted literal concatenation", full == discarded + tail)
    restored = qmod(rational_inverse(discarded), prefix_length + BITS)
    restored += (1 << prefix_length) * tail_seed * pow(3, -sum(discarded), 1 << (prefix_length + BITS))
    verify_residue(full, restored, prefix_length + BITS)
    require("matrix: discarded block prefix restored", True)
    require("matrix: original signed word agrees", original == full[:BITS])

    base = recurrence(BASE, count)
    diff = recurrence((5, 6, 7, 8, 9), count - 1)
    require("recurrence: differences independently generated", [base[j+1]-base[j] for j in range(count-1)] == diff)
    outside_w, outside_n = [7*x for x in base], [11*x for x in base]
    outside_word, _ = matrix_case("outside", outside_w, outside_n)
    companion_power = tuple(tuple(int(i == j) for j in range(5)) for i in range(5))
    positive_power = None
    for exponent in range(1, 31):
        companion_power = tuple(transpose(tuple(mul(COMPANION, col) for col in transpose(companion_power))))
        if all(value > 0 for row in companion_power for value in row):
            positive_power = exponent
            break
    require("recurrence: exact primitive power exists within cap", positive_power is not None)
    require("recurrence: exact real drift", 3**7 > 2**11)
    d, g = [7*x for x in diff], [4*x for x in diff]
    anchors = [11*(x-base[0]) for x in base]
    score = [3*d[j]-2*anchors[j] for j in range(count-1)]
    for j in range(16):
        q = 3*d[j+1]-2*g[j]
        debt = 5*d[j]-q
        require("membership: exact score decrement", score[j+1]-score[j] == -debt)
        require("membership: exact exit clearance", score[j+1]+2*(anchors[j]+d[j]) == q)
        require("membership: all six cone conditions cannot hold", 3*d[j]-2*(d[j]+g[j]) == -diff[j] < 0)
        require("membership: finite positive clearance and decrement", q > 0 and debt > 0)
    require("membership: next anchor is sampled future maximum", all(max(score[j+1:]) == score[j+1] for j in range(16)))
    reject("clearance with wrong gap sign", lambda: require("membership: mutation", score[1] + 2*d[0] == 3*d[1]+2*g[0]))
    require("membership: literal sample has both symbols", set(outside_word) == {0, 1})
    clearances = [3*d[j+1]-2*g[j] for j in range(count-2)]
    debts = [5*d[j]-clearances[j] for j in range(count-2)]
    require("membership: exact initial Q stream", clearances[:5] == [86, 99, 112, 125, 159])
    require("membership: exact initial D stream", debts[:5] == [89, 111, 133, 155, 156])
    require("membership: Q has the scalar recurrence", clearances == recurrence(clearances[:5], len(clearances)))
    require("membership: D has the scalar recurrence", debts == recurrence(debts[:5], len(debts)))
    finite_word = schedule_word(outside_w, outside_n, anchors[24])
    depth = [0]*len(finite_word)
    remaining = 0
    for t in range(len(finite_word)-1, -1, -1):
        remaining = remaining + 1 if finite_word[t] else 0
        depth[t] = remaining
    scores = [3*depth[t]-2*t for t in range(len(finite_word))]
    future = [0]*len(scores)
    best = scores[-1]
    for t in range(len(scores)-1, -1, -1):
        best = max(best, scores[t])
        future[t] = best
    j = 0
    for t in range(anchors[16]):
        while t >= anchors[j+1]:
            j += 1
        actual = scores[t] == future[t]
        predicted = bool(finite_word[t]) and 5*depth[t] >= clearances[j]
        require("word_pd: finite suffix maximum matches literal threshold", actual == predicted)
    require("word_pd: explicit threshold witness", depth[17] == 18 and clearances[0] == 86 and scores[17] == future[17])
    reject("threshold 3h replaces 5h at t=17", lambda: require("word_pd: mutation", (3*depth[17] >= clearances[0]) == (scores[17] == future[17])))
    return positive_power


def cascades():
    position = 0
    preceding_zeros = 0
    word = []
    for index in range(1, 129):
        length = 1 << (index + 4)
        cutoff = 25 * (index + 1)
        u = 3 * length
        generated = []
        while u > cutoff:
            quotient, remainder = divmod(u - 3, 5)
            if quotient <= 0 or len(generated) >= 10000:
                raise ValueError("invalid cascade or exhausted stopping cap")
            generated.append(quotient)
            u = 3 * quotient + remainder + 1
        runs = [*reversed(generated), length]
        block_length = sum(runs) + len(runs)
        anchor = position + block_length - length
        require("cascade: telescoped headroom", 2*sum(generated) == 3*length-u-2*len(generated))
        require("cascade: anchor offset", 2*(anchor-position-1) == 3*length-u)
        require("cascade: total block length", 2*(block_length-1) == 5*length-u)
        if len(generated) >= 2:
            selected_start = position + sum(depth+1 for depth in runs[:-3]) + 1
            require("cascade: last-three start", selected_start == anchor-generated[0]-generated[1]-2)
            if index >= 16:
                prior_ones = selected_start - (preceding_zeros + len(runs)-2)
                ends = (selected_start+runs[-3], selected_start+runs[-3]+1+runs[-2], position+block_length)
                margin = 5000*(position+block_length)-1000*8*prior_ones-(8*prior_ones+8*sum(ends))
                require("cascade: sampled conservative margin", margin > 0)
        if index <= 9:
            for depth in runs:
                word += [0] + [1]*depth
        position += block_length
        preceding_zeros += len(runs)
    require("cascade: literal length", len(word) == 40302)
    ends = [i for i in range(1,len(word)+1) if word[i-1] and (i == len(word) or not word[i])]
    require("cascade: literal number of runs", len(ends) == 55)
    bits = BITS
    terms = []
    prior = 0
    ones = 0
    for endpoint in ends:
        ones += sum(word[prior:endpoint])
        term = unit(endpoint, ones, bits)
        predicted = -2 - sum(terms) + term
        verify_residue(word[:endpoint], predicted, bits)
        require("cascade: backward run-end telescope", True)
        terms.append(term)
        prior = endpoint
    first = ends[0]
    reject("cascade omitted terminal at first run", lambda: verify_residue(word[:first], -2, bits))
    reject("cascade lost initial-zero constant", lambda: verify_residue(word[:first], -1 + terms[0], bits))
    forward_word(inverse_word(word[:BITS], BITS), word[:BITS])
    require("cascade: full-precision forward itinerary", True)


def hypothesis_boundaries():
    # Dropping primitivity while retaining a positive Perron eigenvector
    # permits the initial column to stay in a slower invariant subspace.
    reducible = ((2, 0, 0), (1, 1, 1), (1, 0, 1))
    require("hypotheses: positive Perron vector", mul(reducible, (1, 2, 1)) == (2, 4, 2))
    for j in range(16):
        require("hypotheses: nonprimitive slow orbit", mul(reducible, (0, j, 1)) == (0, j+1, 1))
    periodic = ([1, 0] * (BITS//2))
    require("hypotheses: rational period-two seed", inverse_word(periodic, BITS) == 1)
    # In the primitive 7-eigenvalue example, signed observations orthogonal
    # to the Perron vector yield N_j=6j+1 and W_j=3j+2 instead.
    for j in range(16):
        q = (2*7**j-1-3*j, 2*7**j+3*j, 2*7**j+1)
        require("hypotheses: zero-projection observations", q[1]-q[0] == 6*j+1 and q[2]-q[0] == 3*j+2)
    block = [1, 1, 1, 0, 0, 0]
    periodic = (block * (BITS//len(block)+1))[:BITS]
    require("hypotheses: rational period-six seed", inverse_word(periodic, BITS) == qmod(Fraction(19, 37), BITS))


def main():
    if sys.argv[1:] not in ([], ["--bad-seed"]):
        raise ValueError("unsupported arguments")
    if sys.argv[1:] == ["--bad-seed"]:
        forward_word(0, [1, 0])
        raise ValueError("the required rejection did not occur")
    for size in range(1, 10):
        for word in product((0, 1), repeat=size):
            seed = inverse_word(word, size)
            forward_word(seed, word)
            require("binary: rational and modular inverse composition", seed == qmod(rational_inverse(word), size))
    reject("nonbinary word", lambda: inverse_word([0, 2], 2))
    reject("zero-gap schedule", lambda: schedule_word([0, 1], [0, 1], 1))
    reject("exhausted schedule", lambda: schedule_word([0, 1], [0, 2], 3))
    reject("wrong cylinder seed", lambda: forward_word(0, [1, 0]))
    require("binary: all-ones boundary", inverse_word([1]*BITS, BITS) == (1 << BITS)-1)
    require("binary: all-zero boundary", inverse_word([0]*BITS, BITS) == 0)
    positive_power = matrices()
    cascades()
    hypothesis_boundaries()
    print(json.dumps({
        "scope": "Finite identities and negative controls only",
        "bits": BITS, "matrix_indices": 16, "cascade_blocks": 128,
        "literal_cascade_blocks": 9, "binary_words": 1022,
        "companion_positive_power": positive_power,
        "checks": counts, "total_checks": sum(counts.values()),
        "rejected_inputs": rejections,
    }, indent=2))


if __name__ == "__main__":
    main()
