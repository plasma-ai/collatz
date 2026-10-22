"""Exact prefix-labeled mixed binary--ternary rewriting, no search state."""

from __future__ import annotations

from dataclasses import dataclass

BASE = {'f': 2, 't': 2, '0': 3, '1': 3, '2': 3}
DIGIT = {'f': 0, 't': 1, '0': 0, '1': 1, '2': 2}
LETTERS = tuple(BASE)
Symbol = tuple[int, str]
Word = tuple[Symbol, ...]
LEFT: Symbol = (-1, '<')
RIGHT: Symbol = (-1, '>')


@dataclass(frozen=True)
class Rule:
    """A literal local rule, including every boundary it consumes."""

    kind: str
    lhs: Word
    rhs: Word


def annotate(letters: str, modulus: int, incoming: int = 1) -> Word:
    """Label an unbounded exact prefix; labels are only its residues."""
    result = []
    value = incoming
    for letter in letters:
        result.append((value % modulus, letter))
        value = BASE[letter] * value + DIGIT[letter]
    return tuple(result)


def affine(letters: str) -> tuple[int, int]:
    """Return A,C for left-to-right numerical evaluation A*x+C."""
    a, c = 1, 0
    for letter in letters:
        a, c = BASE[letter] * a, BASE[letter] * c + DIGIT[letter]
    return a, c


def value(word: Word) -> int:
    """Evaluate a boundary-free word from the exact positive value 1."""
    a, c = affine(''.join(letter for _, letter in word))
    return a + c


def valid(word: Word, modulus: int) -> bool:
    """Validate all labels, with exact positive left boundary semantics."""
    return word == annotate(''.join(letter for _, letter in word), modulus)


def rules(bound: int) -> tuple[Rule, ...]:
    """Generate all 8*M+1 rules, M=2**(bound+1), for bound >= 1."""
    if bound < 1:
        raise ValueError('positive depth ceiling required')
    modulus = 2 ** (bound + 1)
    result = []
    for q in range(modulus):
        for b in range(2):
            for d in range(3):
                j, c = divmod(3 * b + d, 2)
                lhs = annotate(('f', 't')[b] + str(d), modulus, q)
                rhs = annotate(str(j) + ('f', 't')[c], modulus, q)
                result.append(Rule('exchange', lhs, rhs))
    for d, rhs_letters in (('0', 't'), ('1', 'ff'), ('2', 'ft')):
        result.append(
            Rule(
                'left',
                (LEFT, *annotate(d, modulus)),
                (LEFT, *annotate(rhs_letters, modulus)),
            )
        )
    for q in range(modulus):
        result.append(Rule('even', ((q, 'f'), RIGHT), (RIGHT,)))
        if (2 * q + 1) % modulus != modulus - 1:
            result.append(Rule('odd', ((q, 't'), RIGHT), ((q, '2'), RIGHT)))
    return tuple(result)


def applications(word: Word, rule_set: tuple[Rule, ...]) -> list[tuple[Rule, Word]]:
    """Every literal rewrite of a canonical word, with its two boundaries."""
    bordered = (LEFT, *word, RIGHT)
    result = []
    for rule in rule_set:
        for i in range(len(bordered) - len(rule.lhs) + 1):
            if bordered[i : i + len(rule.lhs)] == rule.lhs:
                new = bordered[:i] + rule.rhs + bordered[i + len(rule.lhs) :]
                if new[0] != LEFT or new[-1] != RIGHT:
                    raise ValueError('lost a boundary')
                result.append((rule, new[1:-1]))
    return result


def auxiliary_rank(word: Word) -> tuple[int, int]:
    """Trit count, then binary-before-trit inversions."""
    trits = inversions = binaries = 0
    for _, letter in word:
        if BASE[letter] == 2:
            binaries += 1
        else:
            trits += 1
            inversions += binaries
    return trits, inversions


def rank_one(word: Word) -> tuple[int, int, int]:
    """N^3 lexicographic rank for the valid depth-one guarded system."""
    n = value(word)
    return ((5 if n % 2 else 3) * n, *auxiliary_rank(word))


def binary(n: int, modulus: int) -> Word:
    """Canonical binary word; omit its leading 1, represented by LEFT."""
    if n < 1:
        raise ValueError('positive integer required')
    return annotate(''.join('t' if b == '1' else 'f' for b in bin(n)[3:]), modulus)


def prepare_step(word: Word, bound: int) -> tuple[Word, list[tuple[Rule, Word]]]:
    """Prepare a terminal binary digit by actual local auxiliary rewrites."""
    available = rules(bound)
    trace = []
    while word and BASE[word[-1][1]] == 3:
        matches = applications(word, available)
        exchanges = [(r, w) for r, w in matches if r.kind == 'exchange']
        if exchanges:
            selected = exchanges[-1]
        else:
            left = [(r, w) for r, w in matches if r.kind == 'left']
            if len(left) != 1:
                raise ValueError('nonempty all-trit word lacks left conversion')
            selected = left[0]
        if auxiliary_rank(selected[1]) >= auxiliary_rank(word):
            raise ValueError('auxiliary preparation did not descend')
        trace.append(selected)
        word = selected[1]
    return word, trace


def macro_step(word: Word, bound: int) -> tuple[Word | None, list[tuple[Rule, Word]]]:
    """One T step, or halt at 1 / the forbidden odd residue."""
    word, trace = prepare_step(word, bound)
    dynamic = [
        (r, w) for r, w in applications(word, rules(bound)) if r.kind in ('even', 'odd')
    ]
    if not dynamic:
        return None, trace
    if len(dynamic) != 1:
        raise ValueError('ambiguous dynamic step')
    trace.append(dynamic[0])
    return dynamic[0][1], trace
