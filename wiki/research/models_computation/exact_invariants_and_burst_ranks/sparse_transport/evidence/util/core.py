"""Exact integer and finite-vector operations for the sourced core checks.

No helper assumes global Collatz termination. Every search has an explicit
cap and raises on exhaustion instead of classifying a capped orbit.
"""

from collections import defaultdict, deque
from fractions import Fraction
from math import isqrt


ABSORBER = (1, 1)


def valuation(n, prime):
    if n == 0:
        raise ValueError('valuation of zero is not used')
    result = 0
    while n % prime == 0:
        n //= prime
        result += 1
    return result


def step(n, multiplier=3, sign=1):
    return (multiplier*n+sign)//2 if n % 2 else n//2


def burst(n, multiplier=3, sign=1):
    if n <= 0 or n % 2 == 0:
        raise ValueError('positive odd burst source required')
    count = 0
    while n % 2:
        n = step(n, multiplier, sign)
        count += 1
        if n <= 0 or count > 100000:
            raise RuntimeError('literal burst did not finish within its cap')
    while n % 2 == 0:
        n //= 2
    return n


def pi(n):
    if n <= 0 or n % 2 == 0:
        raise ValueError('positive odd integer required')
    primitive, j = n+1, 0
    for prime in (2, 3):
        while primitive % prime == 0:
            primitive //= prime
            j += 1
    return j, primitive


def quotient(state):
    if state in (None, ABSORBER):
        return None
    j, v = state
    n = 3**j*v-1
    return pi(n//(n & -n))


def rank(state):
    j, v = state
    return 2**j*v*v


def states_below(bound):
    states = []
    for j in range(1, bound.bit_length()):
        for v in range(1, isqrt(bound//2**j)+1, 2):
            if v % 3:
                states.append((rank((j, v)), (j, v)))
    return sorted(states)


def region(state):
    j, v = state
    if j == 1:
        return 'A'
    return 'B' if pow(3, j, 4)*v % 4 == 1 else 'D'


def add(*vectors):
    result = defaultdict(Fraction)
    for vector in vectors:
        for state, mass in vector.items():
            result[state] += mass
    return {state: mass for state, mass in result.items() if mass}


def scale(vector, scalar):
    return {state: scalar*mass for state, mass in vector.items() if scalar*mass}


def push(vector):
    result = defaultdict(Fraction)
    for state, mass in vector.items():
        target = quotient(state)
        if target not in (None, ABSORBER):
            result[target] += mass
    return {state: mass for state, mass in result.items() if mass}


def parent_and_cochain(state):
    j, v = state
    atom = {state: Fraction(1)}
    if region(state) == 'A':
        parent = quotient(state)
        return (None if parent == ABSORBER else parent), atom
    if region(state) != 'B':
        raise ValueError('only E states are reassigned')
    parent = j-1, v
    if parent == ABSORBER:
        return None, atom
    h = add(atom, {parent: Fraction(-1)})
    residue = pow(3, j-1, 8)*v % 8
    if residue == 3:
        h = add(h, scale(push({parent: Fraction(1)}), -1))
    elif residue != 7:
        raise ValueError('B source has an impossible parent residue')
    return parent, h


def reduce_source(source):
    pending = {x: mass for x, mass in source.items() if region(x) != 'D'}
    core = {x: mass for x, mass in source.items() if region(x) == 'D'}
    h, generations = {}, 0
    while pending:
        following = {}
        for state, mass in pending.items():
            parent, local_h = parent_and_cochain(state)
            h = add(h, scale(local_h, mass))
            if parent is not None:
                if rank(parent) >= rank(state):
                    raise RuntimeError('source rank failed to decrease')
                if region(parent) == 'D':
                    core = add(core, {parent: mass})
                else:
                    following = add(following, {parent: mass})
        pending = following
        generations += 1
        if generations > 10000:
            raise RuntimeError('finite source reassignment cap exhausted')
    return core, h, generations


def incoming_upper(h, u):
    bound = sum((Fraction(3, 10*(2**i*3**(h-i)*u-1)**2)
                 for i in range(1, h)), Fraction())
    last = 2**h*u-1
    if last % 3 == 1:
        bound += Fraction(6, 5*last*last)
    return bound


def core_return(source):
    if region(source) != 'D':
        raise ValueError('core source required')
    current, lag, steps = quotient(source), Fraction(1), 0
    while current not in (None, ABSORBER) and region(current) != 'D':
        parent, h = parent_and_cochain(current)
        lag += sum(h.values())
        current = parent
        steps += 1
        if steps > 10000:
            raise RuntimeError('core reassignment cap exhausted')
    if lag.denominator != 1:
        raise RuntimeError('nonintegral lag')
    return (None if current == ABSORBER else current), int(lag)


def prefix(state, depth, cache):
    sequence, seen = [], set()
    while state is not None and state not in seen and len(sequence) <= depth:
        sequence.append(state)
        seen.add(state)
        if state not in cache:
            cache[state] = quotient(state)
        state = cache[state]
    return sequence


def q_hitting_time(start, cache):
    current, path, seen = start, [], set()
    while current not in cache:
        if current in seen or len(path) >= 10000:
            raise RuntimeError('Q hitting-time check did not terminate within cap')
        seen.add(current)
        path.append(current)
        current = quotient(current)
    value = cache[current]
    for state in reversed(path):
        value += 1
        cache[state] = value
    return cache[start]


def shortcut_hitting_time(n):
    seen, count = set(), 0
    while n != 1:
        if n in seen or count >= 20000:
            raise RuntimeError('shortcut hitting-time cap or cycle')
        seen.add(n)
        n = step(n)
        count += 1
    return count


def word(n, length):
    bits, odd, carry = [], 0, 0
    for position in range(length):
        bit = n % 2
        bits.append(bit)
        if bit:
            odd += 1
            carry = 3*carry+2**position
        n = step(n)
    return bits, odd, carry, n


def corner(depth, epsilon):
    two, three = 2**depth, 3**depth
    return epsilon+three*((-(epsilon+1)*pow(three, -1, two)) % two)


def smaller_in_ball(source, radius):
    todo, seen = deque([(source, 0)]), {source}
    while todo:
        n, depth = todo.popleft()
        if depth == radius:
            continue
        children = [step(n), 2*n]
        if n % 3 == 2:
            children.append((2*n-1)//3)
        for child in children:
            if child < source:
                return child
            if child not in seen:
                seen.add(child)
                todo.append((child, depth+1))
        if len(seen) > 400000:
            raise RuntimeError('graph ball state cap exhausted; no verdict')
    return None


def center_prefix(e, bits):
    base, target, mu = 3**(2**e), 1-2**(e+2), 0
    for bit in range(bits):
        modulus = 2**(e+3+bit)
        if pow(base, mu, modulus) != target % modulus:
            mu += 2**bit
        if pow(base, mu, modulus) != target % modulus:
            raise RuntimeError('center bit lift failed')
    return mu
