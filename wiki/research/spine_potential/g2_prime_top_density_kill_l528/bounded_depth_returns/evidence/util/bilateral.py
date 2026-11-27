"""Exact joint dyadic and ternary interval recursion for P5 anchors."""

from functools import lru_cache

from .arithmetic import valuation
from .checks import require

def p5_future(z, time_target):
    elapsed = 0
    while elapsed < time_target:
        d = valuation(z)
        if d not in (2, 3):
            return False
        z = (3 ** d * z + 2 ** d) // 2 ** (d + 1)
        elapsed += d + 1
    return valuation(z) in (2, 3)

@lru_cache(maxsize=200000)
def p5_past(z, odd_remaining):
    if odd_remaining <= 0:
        return True
    numerator = 2 * z - 1
    for d in (2, 3):
        if numerator % 3 ** d == 0:
            previous = 2 ** d * (numerator // 3 ** d)
            if previous >= 4 and p5_past(previous, odd_remaining - d):
                return True
    return False

def first_at_least(residue, modulus, lo):
    return residue + (lo - residue + modulus - 1) // modulus * modulus

def targets(bits):
    odd = 0
    while 3 ** odd <= 2 ** (bits + 1):
        odd += 1
    return (bits + 1, odd)

def forward_cylinders(bits, node_limit=3000000):
    """Enumerate exactly the allowed forward residues meeting the interval."""
    lo, hi = (1 << bits, 1 << bits + 1)
    time_target, odd_target = targets(bits)
    found, nodes, pruned = ([], 0, 0)
    stack = [(0, 0, 0)]
    while stack:
        length, odds, deposit = stack.pop()
        nodes += 1
        if nodes > node_limit:
            raise RuntimeError('forward node ceiling reached')
        modulus = 1 << length
        residue = -deposit * pow(3 ** odds, -1, modulus) % modulus
        z = first_at_least(residue, modulus, lo)
        if z >= hi:
            pruned += 1
            continue
        if length >= time_target:
            require(z + modulus >= hi, 'z + modulus >= hi')
            endpoint = (3 ** odds * z + deposit) // modulus
            if valuation(endpoint) in (2, 3):
                require(p5_future(z, time_target), 'p5_future(z, time_target)')
                found.append(z)
            continue
        for d in (2, 3):
            stack.append((length + d + 1, odds + d, 3 ** d * deposit + (1 << length + d)))
    found.sort()
    require(len(found) == len(set(found)), 'len(found) == len(set(found))')
    both = [z for z in found if p5_past(z, odd_target)]
    return {'bits': bits, 'future': found, 'both': both, 'nodes': nodes, 'pruned': pruned}

def crt_cylinders(bits, node_limit=3000000):
    """Alternate exact 2-adic future and 3-adic past interval cylinders.

    Once the joint modulus exceeds the interval width, test its unique
    possible integer directly through the remaining adaptive windows.
    Different possible pasts are deduplicated only at the final integers.
    """
    lo, hi = (1 << bits, 1 << bits + 1)
    time_target, odd_target = targets(bits)
    stack = [(0, 0, 0, 0, 0, 0)]
    found, nodes, pruned, unique = (set(), 0, 0, 0)
    states = {}
    while stack:
        length, odds, deposit, past_time, past_odds, past_deposit = stack.pop()
        nodes += 1
        if nodes > node_limit:
            raise RuntimeError('CRT node ceiling reached')
        mod2, mod3 = (1 << length, 3 ** past_odds)
        r2 = -deposit * pow(3 ** odds, -1, mod2) % mod2
        r3 = past_deposit * pow(1 << past_time, -1, mod3) % mod3
        residue = r2 + mod2 * ((r3 - r2) * pow(mod2, -1, mod3) % mod3)
        modulus = mod2 * mod3
        require(residue % mod2 == r2 and residue % mod3 == r3, 'residue % mod2 == r2 and residue % mod3 == r3')
        positive_lo = (past_deposit + 4 * mod3 + (1 << past_time) - 1) // (1 << past_time)
        z = first_at_least(residue, modulus, max(lo, positive_lo))
        if z >= hi:
            pruned += 1
            continue
        depth_key = (length, past_odds)
        states[depth_key] = states.get(depth_key, 0) + 1
        if modulus >= hi - lo:
            require(z + modulus >= hi, 'z + modulus >= hi')
            unique += 1
            if p5_future(z, time_target) and p5_past(z, odd_target):
                found.add(z)
            continue
        require(length < time_target and past_odds < odd_target, 'length < time_target and past_odds < odd_target')
        if mod2 <= mod3:
            for d in (2, 3):
                stack.append((length + d + 1, odds + d, 3 ** d * deposit + (1 << length + d), past_time, past_odds, past_deposit))
        else:
            for d in (2, 3):
                stack.append((length, odds, deposit, past_time + d + 1, past_odds + d, (1 << d + 1) * past_deposit + (1 << d) * mod3))
    return {'bits': bits, 'both': sorted(found), 'nodes': nodes, 'pruned': pruned, 'singleton_tests': unique, 'max_coordinate_state_count': max(states.values(), default=0), 'live_coordinate_levels': len(states)}

def quadratic_word(count):
    c, odds = (64, 0)
    result = []
    for i in range(count):
        new = odds
        while 3 ** new * c * c < (1 << i + 1) * (i + 1 + c) ** 2:
            new += 1
        require(new - odds in (0, 1), 'new - odds in (0, 1)')
        result.append(new - odds)
        odds = new
    return result
