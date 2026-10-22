"""Delay/division word loops, evaluated by cutting feedback at delay cells."""

from __future__ import annotations


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def word_loop(word: str, input_bits: list[int]) -> list[int]:
    require(
        bool(word) and set(word) <= {'D', 'T'} and 'D' in word, 'invalid causal word'
    )
    k = word.count('T')
    external = [0] * k
    state = [0] * len(word)
    cut = word.index('D')
    addition = 0
    answer = []
    for bit in input_bits:
        require(bit in (0, 1), 'nonbinary input')
        value = bit
        for j in range(k):
            out = (value - external[j]) % 2
            external[j] = (3 * out + external[j] - value) // 2
            value = out
        # Cut at one delay. This topological evaluation has no host recursion.
        next_state = [0] * len(word)

        def advance(position: int, incoming: int) -> int:
            if word[position] == 'D':
                next_state[position] = incoming
                return state[position]
            out = (incoming - state[position]) % 2
            next_state[position] = (3 * out + state[position] - incoming) // 2
            return out

        signal = state[cut]
        for position in range(cut + 1, len(word)):
            signal = advance(position, signal)
        total = value + signal + addition
        output, next_addition = total % 2, total // 2
        answer.append(output)
        signal = output
        for position in range(cut):
            signal = advance(position, signal)
        next_state[cut] = signal
        require(
            next_addition in (0, 1) and all(0 <= x <= 2 for x in external),
            'carry escaped',
        )
        require(
            all(
                x in (0, 1) if kind == 'D' else x in (0, 1, 2)
                for kind, x in zip(word, next_state)
            ),
            'loop carry escaped',
        )
        state, addition = next_state, next_addition
    return answer


def mediant_word(a: int, k: int) -> str:
    """A path word from the two fixed concatenation moves, for coprime a,k."""
    from math import gcd

    require(a >= 1 and k >= 0 and gcd(a, k) == 1, 'nonprimitive coordinate')
    if k == 0:
        return 'D'
    left, right = (0, 1, 'T'), (1, 0, 'D')
    while True:
        aa, kk = left[0] + right[0], left[1] + right[1]
        word = left[2] + right[2]
        if (aa, kk) == (a, k):
            return word
        if a * kk < aa * k:
            right = aa, kk, word
        else:
            left = aa, kk, word
