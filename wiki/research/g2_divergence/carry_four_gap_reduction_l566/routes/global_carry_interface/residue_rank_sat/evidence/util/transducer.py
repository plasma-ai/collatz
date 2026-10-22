"""Exact certificates for signed envelopes on canonical positive binary words."""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from fractions import Fraction

State = tuple[int, int, int]
Edge = tuple[State, int, int, State]


def bits(n: int) -> tuple[int, ...]:
    """The complete canonical expansion, least significant bit first."""
    if n < 1:
        raise ValueError('positive integer required')
    return tuple(int(b) for b in bin(n)[2:][::-1])


def advance(state: State, digit: int, memory: int) -> tuple[int, State]:
    """One exact multiplication-by-three carry transition."""
    qi, qo, carry = state
    output = (3 * digit + carry) % 2
    modulus = 2**memory
    return output, (
        (2 * qi + digit) % modulus,
        (2 * qo + output) % modulus,
        (3 * digit + carry) // 2,
    )


def start(residue: int, memory: int, prefix_length: int) -> tuple:
    """Consume a prescribed low odd prefix, using T(2p+1)=3p+2."""
    incoming = tuple((residue >> i) & 1 for i in range(prefix_length))
    if not incoming or incoming[0] != 1:
        raise ValueError('odd low prefix required')
    outgoing = []
    carry = 2
    for digit in incoming[1:]:
        outgoing.append((3 * digit + carry) % 2)
        carry = (3 * digit + carry) // 2
    qi = qo = 0
    modulus = 2**memory
    for digit in incoming:
        qi = (2 * qi + digit) % modulus
    for digit in outgoing:
        qo = (2 * qo + digit) % modulus
    return incoming, tuple(outgoing), (qi, qo, carry)


def graph(residue: int, memory: int, prefix_length: int) -> tuple:
    """Enumerate every reachable state and both edges, with no length cutoff."""
    root = start(residue, memory, prefix_length)[2]
    seen = {root}
    queue = deque([root])
    edges: list[Edge] = []
    while queue:
        state = queue.popleft()
        for digit in range(2):
            output, after = advance(state, digit, memory)
            edges.append((state, digit, output, after))
            if after not in seen:
                seen.add(after)
                queue.append(after)
    return root, tuple(sorted(seen)), tuple(edges)


def odd_output(n: int) -> tuple[int, ...]:
    """Produce all output bits by local carries, without calling shortcut T."""
    word = bits(n)
    if word[0] != 1:
        raise ValueError('odd input required')
    carry = 2
    output = []
    for digit in word[1:]:
        output.append((3 * digit + carry) % 2)
        carry = (3 * digit + carry) // 2
    output.extend(bits(carry))
    return tuple(output)


@dataclass(frozen=True)
class Envelope:
    """Rational digit costs; component zero is canonical binary length."""

    bound: int
    memory: int
    dimension: int
    prefix_length: int
    cost: tuple
    initial: tuple
    terminal: tuple

    @classmethod
    def read(cls, data: dict) -> Envelope:
        """Read exact rational coefficients without any solver dependency."""
        return cls(
            data['bound'],
            data['memory'],
            data['dimension'],
            data['prefix_length'],
            tuple(
                tuple(tuple(Fraction(x) for x in pair) for pair in row)
                for row in data['cost']
            ),
            tuple(tuple(Fraction(x) for x in row) for row in data['initial']),
            tuple(tuple(Fraction(x) for x in row) for row in data['terminal']),
        )

    def word_cost(self, component: int, word: tuple[int, ...]) -> Fraction:
        """Sum the initial and digit charges, excluding the terminal charge."""
        q = word[0]
        result = self.initial[component][q]
        for digit in word[1:]:
            result += self.cost[component][q][digit]
            q = (2 * q + digit) % (2**self.memory)
        return result

    def component_rank(self, component: int, n: int) -> Fraction:
        """Evaluate one signed canonical word cost exactly."""
        word = bits(n)
        q = 0
        for digit in word:
            q = (2 * q + digit) % (2**self.memory)
        return self.word_cost(component, word) + self.terminal[component][q]

    def rank(self, n: int) -> Fraction:
        """Maximum of the components, including the binary-length baseline."""
        return max(self.component_rank(i, n) for i in range(self.dimension))

    def finish(self, source: int, target: int, state: State) -> Fraction:
        """Terminal drop after flushing the nonzero multiplication carry."""
        qi, qo, carry = state
        if qi % 2 != 1 or carry not in (1, 2):
            raise ValueError('canonical positive input endpoint required')
        extra = Fraction(0)
        for digit in bits(carry):
            extra += self.cost[target][qo][digit]
            qo = (2 * qo + digit) % (2**self.memory)
        return self.terminal[source][qi] - self.terminal[target][qo] - extra


def envelope_errors(data: dict) -> list[str]:
    """Replay complete graph potentials, all boundary cases, and coercivity."""
    try:
        return _envelope_errors(data)
    except (KeyError, IndexError, TypeError, ValueError, ZeroDivisionError) as error:
        return [f'malformed certificate: {error}']


def _envelope_errors(data: dict) -> list[str]:
    model = Envelope.read(data)
    bound, memory = model.bound, model.memory
    dimension, prefix_length = model.dimension, model.prefix_length
    if min(bound, memory, dimension) < 1 or prefix_length < bound + 1:
        return ['invalid parameters']
    modulus = 2**memory
    if (
        len(model.cost) != dimension
        or len(model.initial) != dimension
        or len(model.terminal) != dimension
        or any(len(row) != modulus for row in model.cost)
        or any(len(pair) != 2 for row in model.cost for pair in row)
        or any(len(row) != 2 for row in model.initial)
        or any(len(row) != modulus for row in model.terminal)
    ):
        return ['coefficient dimensions']
    if (
        any(x != 1 for pair in model.cost[0] for x in pair)
        or model.initial[0] != (1, 1)
        or any(model.terminal[0])
    ):
        return ['missing binary-length baseline']
    errors = []
    expected_even = {f'{b}:{j}' for b in range(2) for j in range(dimension)}
    if (
        set(data['even_policies']) != expected_even
        or set(data['even_potentials']) != expected_even
    ):
        return ['even policy coverage']
    for digit in range(2):
        for target in range(dimension):
            key = f'{digit}:{target}'
            source = data['even_policies'][key]
            if not isinstance(source, int) or not 0 <= source < dimension:
                return ['invalid even source component']
            raw = data['even_potentials'][key]
            if set(raw) != {str(q) for q in range(modulus)}:
                return ['even potential coverage']
            phi = {int(q): Fraction(p) for q, p in raw.items()}
            initial_drop = (
                model.initial[source][0]
                + model.cost[source][0][digit]
                - model.initial[target][digit]
            )
            if initial_drop < phi[digit]:
                errors.append(f'even {key}: initial')
            for q in range(modulus):
                for b in range(2):
                    after = (2 * q + b) % modulus
                    drop = model.cost[source][q][b] - model.cost[target][q][b]
                    if phi[q] + drop < phi[after]:
                        errors.append(f'even {key}: edge {q},{b}')
                if (
                    q % 2
                    and phi[q] + model.terminal[source][q] < model.terminal[target][q]
                ):
                    errors.append(f'even {key}: terminal {q}')
    guard = 2 ** (bound + 1)
    residues = tuple(q for q in range(1, 2**prefix_length, 2) if q % guard != guard - 1)
    expected_odd = {f'{q}:{j}' for q in residues for j in range(dimension)}
    if set(data['policies']) != expected_odd or set(data['potentials']) != expected_odd:
        return ['odd policy coverage']
    for residue in residues:
        incoming, outgoing, _ = start(residue, memory, prefix_length)
        root, states, edges = graph(residue, memory, prefix_length)
        expected_states = {':'.join(map(str, s)) for s in states}
        for target in range(dimension):
            key = f'{residue}:{target}'
            source = data['policies'][key]
            if not isinstance(source, int) or not 0 <= source < dimension:
                return ['invalid odd source component']
            raw = data['potentials'][key]
            if set(raw) != expected_states:
                return ['odd potential coverage']
            phi = {tuple(map(int, s.split(':'))): Fraction(p) for s, p in raw.items()}
            initial_drop = model.word_cost(source, incoming) - model.word_cost(
                target, outgoing
            )
            if initial_drop < phi[root]:
                errors.append(f'odd {key}: initial')
            for state, digit, output, after in edges:
                qi, qo, _ = state
                drop = model.cost[source][qi][digit] - model.cost[target][qo][output]
                if phi[state] + drop < phi[after]:
                    errors.append(f'odd {key}: edge {state},{digit}')
            for state in states:
                if (
                    state[0] % 2
                    and phi[state] + model.finish(source, target, state) < 0
                ):
                    errors.append(f'odd {key}: terminal {state}')
    for n in range(3, 2 ** (prefix_length - 1), 2):
        if n % guard != guard - 1 and model.rank(n) < model.rank((3 * n + 1) // 2):
            errors.append(f'short odd input {n}')
    return errors
