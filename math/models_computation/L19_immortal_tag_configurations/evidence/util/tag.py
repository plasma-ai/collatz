"""Claim-local tag-system, R-membership, and census machinery for L19.

The 2-tag convention of the claim: a word of length < 2 is halted;
one step deletes the first two symbols and appends the production of
the deleted head symbol. D is De Mol's system P(a) = bc, P(b) = a,
P(c) = aaa; n >= 1 is encoded as a^n. R = a*(bc)* U (bc)*a* U
c(bc)*a* is L18's invariant, re-implemented here twice (anchored
regex and shape test) so the R-avoidance leg does not lean on a
single tester.

Everything here is exact string/integer arithmetic; no floats, no
randomness.
"""

import re
from itertools import product

D_PRODUCTIONS = {'a': 'bc', 'b': 'a', 'c': 'aaa'}

R_REGEX = re.compile(r'a*(?:bc)*|(?:bc)*a*|c(?:bc)*a*')


def step(word, productions=D_PRODUCTIONS):
    """One tag step; None if the word is halted."""
    if len(word) < 2:
        return None
    return word[2:] + productions[word[0]]


def is_pure_a(word):
    return len(word) > 0 and set(word) == {'a'}


def in_r_regex(word):
    """R-membership tester 1: the anchored regular expression."""
    return R_REGEX.fullmatch(word) is not None


def in_r_shapes(word):
    """R-membership tester 2: direct decomposition into the shapes."""
    def is_bc(text):
        return len(text) % 2 == 0 and text == 'bc' * (len(text) // 2)
    a_prefix = len(word) - len(word.lstrip('a'))
    a_suffix = len(word) - len(word.rstrip('a'))
    if is_bc(word[a_prefix:]):
        return True                                 # a^i (bc)^j
    if is_bc(word[:len(word) - a_suffix]):
        return True                                 # (bc)^j a^i
    if word[:1] == 'c' and is_bc(word[1:len(word) - a_suffix]):
        return True                                 # c (bc)^j a^i
    return False


def crit_internal_block(word):
    """crit-1: some maximal a-block has b/c on both sides."""
    blocks = re.finditer(r'a+', word)
    return any(match.start() > 0 and match.end() < len(word)
               for match in blocks)


def crit_both_ends(word):
    """crit-2: starts AND ends with a while containing a b or c."""
    return (word[:1] == 'a' and word[-1:] == 'a'
            and any(letter in 'bc' for letter in word))


def cycle_words(start, period, productions=D_PRODUCTIONS):
    """The iterates start, step(start), ..., step^(period-1)(start)."""
    words = [start]
    for _ in range(period - 1):
        words.append(step(words[-1], productions))
    return words


def run_census(max_len, cycles, productions=D_PRODUCTIONS,
               step_guard=5000, len_guard=8192, k_bound=29):
    """Classify every nonempty word of length <= max_len.

    Returns (per_length_immortals, total_words, max_first_hit_k).
    cycles is the set of all on-cycle words; a path repeat OUTSIDE it
    raises (third cycle), a guard hit raises (unresolved word), and a
    first pure-a hit a^k with k < 2 or k > k_bound raises. The memo
    holds HALT/IMMORTAL verdicts for every word visited.
    """
    memo = {}
    immortals = {}
    total = 0
    max_first_k = 0
    for length in range(1, max_len + 1):
        for letters in product('abc', repeat=length):
            word = ''.join(letters)
            total += 1
            path = []
            path_set = set()
            current = word
            verdict = None
            while True:
                if current in memo:
                    verdict = memo[current]
                    break
                if is_pure_a(current) and len(current) >= 2:
                    k = len(current)
                    if not 2 <= k <= k_bound:
                        raise AssertionError(f'first-hit k = {k} at {word}')
                    max_first_k = max(max_first_k, k)
                    verdict = 'HALT'                # grounded: a^k halts
                    break
                if len(current) < 2:
                    verdict = 'HALT'
                    break
                if current in cycles:
                    verdict = 'IMMORTAL'
                    break
                path.append(current)
                path_set.add(current)
                if len(path) > step_guard:
                    raise AssertionError(f'step guard hit at {word}')
                current = step(current, productions)
                if len(current) > len_guard:
                    raise AssertionError(f'length guard hit at {word}')
                if current in path_set and current not in cycles:
                    raise AssertionError(f'third cycle via {word}')
            for visited in path:
                memo[visited] = verdict
            memo[word] = verdict
            if verdict == 'IMMORTAL':
                immortals[length] = immortals.get(length, 0) + 1
    return immortals, total, max_first_k
