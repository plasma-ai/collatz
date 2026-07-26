"""Claim-local tag-system and semiring machinery for L41.

The 2-tag convention of the claim: a word of length < 2 is halted;
one step deletes the first two symbols and appends the production of
the deleted head symbol. D is De Mol's system P(a) = bc, P(b) = a,
P(c) = aaa; n >= 1 is encoded as a^n. Matrix helpers implement the
(C3) standard-form natural interpretations and the (C4) arctic
(max-plus over N u {-oo}) trajectory t(n) = u ox M_a^(ox n) ox v;
NEG_INF (None) is the max-plus additive identity.

Everything here is exact integer arithmetic; no floats. Randomness
enters only through callers passing a seeded random.Random.
"""

D_PRODUCTIONS = {'a': 'bc', 'b': 'a', 'c': 'aaa'}

NEG_INF = None  # max-plus additive identity (-oo)


def step(word, productions=D_PRODUCTIONS):
    """One tag step; None if the word is halted."""
    if len(word) < 2:
        return None
    return word[2:] + productions[word[0]]


def segment_words(n, productions=D_PRODUCTIONS, fuel=10**6):
    """All words of the segment of a^n: a^n, ..., the next pure-a
    word inclusive; None if the run halts or exhausts fuel first."""
    word = 'a' * n
    words = [word]
    for _ in range(fuel):
        word = step(word, productions)
        if word is None:
            return None
        words.append(word)
        if set(word) == {'a'}:
            return words
    return None


def collatz_t(n):
    """The shortcut map T."""
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def mat_vec(matrix, vector):
    """Matrix-vector product over N (exact integers)."""
    return [sum(row[k] * vector[k] for k in range(len(vector)))
            for row in matrix]


def word_value(mats, vector, word):
    """mu(word) = (M_(w_1) ... M_(w_k) v)[0], applied right to left."""
    out = list(vector)
    for letter in reversed(word):
        out = mat_vec(mats[letter], out)
    return out[0]


def mp_mul(a, b):
    """Max-plus matrix product over N u {-oo}."""
    d = len(a)
    out = [[NEG_INF] * d for _ in range(d)]
    for i in range(d):
        for j in range(d):
            best = NEG_INF
            for k in range(d):
                if a[i][k] is NEG_INF or b[k][j] is NEG_INF:
                    continue
                cand = a[i][k] + b[k][j]
                if best is NEG_INF or cand > best:
                    best = cand
            out[i][j] = best
    return out


def mp_form(u, a, v):
    """u ox A ox v in max-plus (u, v lists over N u {-oo})."""
    best = NEG_INF
    d = len(a)
    for i in range(d):
        for j in range(d):
            if u[i] is NEG_INF or a[i][j] is NEG_INF or v[j] is NEG_INF:
                continue
            cand = u[i] + a[i][j] + v[j]
            if best is NEG_INF or cand > best:
                best = cand
    return best


def arctic_trajectory(u, a, v, n_max):
    """[t(0), ..., t(n_max)] with t(n) = u ox A^(ox n) ox v."""
    d = len(a)
    power = [[0 if i == j else NEG_INF for j in range(d)] for i in range(d)]
    trajectory = []
    for _ in range(n_max + 1):
        trajectory.append(mp_form(u, power, v))
        power = mp_mul(power, a)
    return trajectory


def detect_residue_rates(trajectory, tail_from, p_max=60):
    """Smallest p <= p_max with t(n + p) - t(n) constant per residue
    class of n mod p on the tail; returns (p, {residue: increment})
    or None. Exact integers; increment d_r encodes the rate d_r/p."""
    last = len(trajectory) - 1
    for p in range(1, p_max + 1):
        increments = {}
        ok = True
        for n in range(tail_from, last - p + 1):
            delta = trajectory[n + p] - trajectory[n]
            if increments.setdefault(n % p, delta) != delta:
                ok = False
                break
        if ok:
            return p, increments
    return None
