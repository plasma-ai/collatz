"""Exact tests for finite-return traps and a ternary inverse-word reserve."""

from .stages import c, check, rho, rule


def lift_exponent(bits):
    exponent = 1
    for k in range(3, bits):
        modulus = 2**(k+1)
        if pow(3, exponent, modulus) != (-5) % modulus:
            exponent += 2**(k-2)
        check(pow(3, exponent, modulus) == (-5) % modulus, ('lift', k))
    return exponent


def smaller_q_parents(x):
    """Complete rho-smaller direct Q predecessors, without truncating ell.

    A rho-smaller parent has J with 2**J < rho(x), and hence
    N=3**J V < rho(x)*(3/2)**J. The bound below is deliberately loose.
    """
    h, u = x
    R = rho(x)
    max_j = (R-1).bit_length()-1
    max_n_numerator = R * 3**max_j
    max_n_denominator = 2**max_j
    result = set()
    for i in range(1, h+1):
        odd_endpoint = 2**i*3**(h-i)*u-1
        ell = 1
        while (2**ell*odd_endpoint+1)*max_n_denominator < max_n_numerator:
            n = 2**ell*odd_endpoint+1
            j = c.valuation(n, 3)
            if j:
                p = j, n//3**j
                if rho(p) < R:
                    check(c.quotient(p) == x, ('parent_reconstruction', x, p))
                    result.add(p)
            ell += 1
    return sorted(result, key=rho)


def smaller_integer_predecessors(D):
    n, target = 3**D, (3**(D+1)+1)//2
    cache = {1: None, target: (0, 0)}
    witnesses = []
    for m in range(1, n):
        current, path, seen = m, [], set()
        while current not in cache:
            check(current not in seen and len(path) < 10000, ('unresolved', D, m))
            seen.add(current)
            path.append(current)
            current = c.step(current)
        outcome = cache[current]
        for source in reversed(path):
            if outcome is not None:
                odd, steps = outcome
                outcome = odd+source % 2, steps+1
            cache[source] = outcome
        outcome = cache[m]
        if outcome is not None:
            odd, steps = outcome
            check(odd > D+1, ('ternary_reserve_failure', D, m, outcome))
            witnesses.append({'m': m, 'odd': odd, 'steps': steps})
    return {'D': D, 'n': n, 'target': target,
            'smaller_predecessors': len(witnesses),
            'least_witness': witnesses[0] if witnesses else None,
            'least_odd_witness': min(witnesses, key=lambda row: row['odd']) if witnesses else None,
            'all_smaller_starts_decided': True}


def run():
    result = {'scope': 'Finite exact tests; the arbitrary-depth claims need the written algebra.'}
    trap_rows = []
    for lookahead in (1, 2, 3, 4):
        bits = 3*(lookahead+2)
        D = lift_exponent(bits)
        n = 3**D
        x = c.pi(n)
        check(x == (2, (n+1)//4), ('packet_address', lookahead, D))
        p, h, label = rule(x, lookahead)
        check(p == x and not h and label == 'stuck', ('packet_not_stuck', lookahead, D))
        current = x
        for t in range(lookahead+1):
            nt = 9**t*(n+5)//8**t-5
            check(8**t*(nt+5) == 9**t*(n+5), ('packet_integrality', t))
            check(current == c.pi(nt) and current[0] == 2 and c.region(current) == 'D',
                  ('packet_prefix', lookahead, D, t))
            if t < lookahead:
                following = c.quotient(current)
                check(rho(following) > rho(current), ('packet_not_expanding', t))
                current = following
        s = c.valuation(n+5, 2)
        complete = (s-1)//3
        e = s-3*complete
        C = (n+5)//2**s
        endpoint = 2**e*9**complete*C-5
        direct = n
        for _ in range(complete):
            direct = c.burst(direct)
        check(direct == endpoint, ('packet_escape', lookahead, D))
        trap_rows.append({'lookahead': lookahead, 'binary_guard_bits': bits, 'D': D,
                          'n_bits': n.bit_length(), 'valuation_n_plus_5': s,
                          'complete_OOE_bursts': complete, 'escape_e': e,
                          'escape_address_j': c.pi(endpoint)[0]})
    result['ternary_power_traps'] = trap_rows

    parent_rows = []
    for D in range(1, 42, 2):
        x = c.pi(3**D)
        parents = smaller_q_parents(x)
        check(not parents, ('smaller_direct_parent', D, parents))
        parent_rows.append({'D': D, 'rho_bits': rho(x).bit_length(), 'parents': parents})
    result['complete_direct_parent_checks'] = parent_rows
    result['all_smaller_integer_checks'] = [smaller_integer_predecessors(D) for D in (1, 3, 5, 7, 9)]
    return result
