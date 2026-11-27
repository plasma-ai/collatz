"""Complete native block closures and final-wait lifts at fixed ordinary sources.

States (u,c,e) denote (u*2^(N+2)+c)/3^e. A cap raises an error in
the checker; it is never interpreted as language exhaustion.
"""
from functools import lru_cache

from .core import C0, D, N0, P, JSTAR, check


@lru_cache(maxsize=None)
def power_two_ternary(n, precision):
    return pow(2, n, 3**precision)


def inverse_data(word, multiplier=3, even_sign=-1):
    b, B = 0, 0
    for letter in word:
        B *= 2
        if letter == 'O':
            b += 1
        else:
            B -= even_sign*multiplier**b
    return len(word), b, B


def rotations(word):
    return {word[i:]+word[:i] for i in range(len(word))}


def cycle_blocks():
    words = {'O'} | rotations('EO') | rotations('EOO')
    words |= rotations('EEEOOOEOOOO')
    return {w: inverse_data(w) for w in sorted(words)}


def symbolic_v3(u, v, e, n):
    """Exact v3 of (u*2^n+v)/3^e, not a precision-cap success."""
    check(u != 0 and abs(v).bit_length() < n, 'nonzero symbolic integer')
    precision = max(e+8, 32)
    while True:
        mod = 3**precision
        residue = (u*pow(2, n, mod)+v) % mod
        if residue:
            val = 0
            while residue % 3 == 0:
                residue //= 3
                val += 1
            check(val >= e, 'nonintegral symbolic state')
            return val-e
        precision *= 2


def original_price(state, n):
    u, v, e = state
    p = D*u-2**34*3**e
    q = D*v-(D-C0)*3**e
    check(abs(q).bit_length() < n, 'price separation needs more work')
    return (p > 0)-(p < 0) if p else (q > 0)-(q < 0)


def apply_inverse(state, word):
    u, v, e = state
    for c in word:
        u *= 2
        v *= 2
        if c == 'E':
            v -= 3**e
        else:
            e += 1
    return u, v, e


def pumped_closure(j, cap=5000, retain_prefixes=False):
    """Attempt the whole block monoid, with explicit complete/capped status."""
    n = N0+P*j+2
    blocks = cycle_blocks()
    stack = [((1, -4, 0), '')]
    seen, payers, prefixes = set(), [], {(1, -4, 0): ''}
    max_clock = max_odd = max_native_prefix = 0
    while stack and len(seen) < cap:
        state, word = stack.pop()
        if state in seen:
            continue
        seen.add(state)
        max_clock, max_odd = max(max_clock, len(word)), max(max_odd, state[2])
        if original_price(state, n) < 0:
            payers.append(dict(word=word, u=state[0], v=state[1], e=state[2]))
            continue
        u, v, e = state
        for block, (L, b, B) in blocks.items():
            # Include every native partial block, even when its next O
            # would fail admission. A payer may occur before a boundary.
            partial, partial_word, native = state, word, True
            for letter in block:
                pu, pv, pe = partial
                if letter == 'O' and symbolic_v3(pu, pv, pe, n) == 0:
                    native = False
                    break
                partial = apply_inverse(partial, letter)
                partial_word += letter
                prefixes.setdefault(partial, partial_word)
                max_native_prefix = max(max_native_prefix, len(partial_word))
                if original_price(partial, n) < 0:
                    payers.append(dict(word=partial_word, u=partial[0],
                                       v=partial[1], e=partial[2]))
                    # Continue checking all boundary states; the finite
                    # prefix closure need not stop at its first payer.
                    break
            d = 2**L-3**b
            valuation = symbolic_v3(d*u, d*v-B*3**e, e, n)
            if valuation >= b:
                stack.append((apply_inverse(state, block), word+block))
    result = dict(complete=not stack, states=len(seen), pending=len(stack),
                  max_clock=max_clock, max_odd=max_odd,
                  max_native_prefix=max_native_prefix, payers=payers)
    if retain_prefixes:
        result['prefixes'] = prefixes
    return result


def final_free_gap(state, j):
    """Exhaust every E^r O^v final suffix, with unbounded r,v initially.

    A payer has r<v<N because Q>=2^v, R<2^N, and the initial H>=R>4.
    The least admitted r modulo 2*3^(v-1) is lifted until it reaches N.
    Since these least lifts never decrease, this terminates the entire
    infinite suffix language exactly. A cap is a failure, never a proof.
    """
    N, n = N0+P*j, N0+P*j+2
    check(original_price(state, n) >= 0, 'free-gap start already pays')
    u, c, e = state

    def hminus_one_mod(precision):
        mod = 3**(e+precision)
        residue = (u*power_two_ternary(n, e+precision)+c-3**e) % mod
        check(residue % 3**e == 0, 'free-gap start integrality')
        return residue//3**e

    residue = hminus_one_mod(1)
    if residue == 0:
        return dict(complete=True, dead=True, tested_levels=0, payers=[])
    r, period, v = (0 if residue == 2 else 1), 2, 1
    precision = max(64, N.bit_length()+16)
    modulus = 3**precision
    h = hminus_one_mod(precision)
    two_r, two_period, small_modulus = 2**r, 4, 3
    payers, small_lifts = [], []
    while r < N:
        if v >= N:
            return dict(complete=True, dead=False, tested_levels=v-1,
                        reason='all remaining v>=N', small_lifts=small_lifts,
                        payers=payers)
        if r < v:
            candidate = apply_inverse(state, 'E'*r+'O'*v)
            small_lifts.append((v, r, original_price(candidate, n)))
            if original_price(candidate, n) < 0:
                payers.append(dict(r=r, v=v, state=candidate))
                # Price is already paid, so the diagnostic need not retain
                # longer words from this starting prefix.
                return dict(complete=True, dead=False, tested_levels=v,
                            small_lifts=small_lifts, payers=payers)
        if v+1 > precision:
            precision *= 2
            modulus = 3**precision
            h = hminus_one_mod(precision)
            two_r = pow(2, r, modulus)
            two_period = pow(2, period, modulus)
        next_modulus = 3*small_modulus
        check(two_period % next_modulus == 1+small_modulus,
              'primitive-root binomial lift')
        residue = (two_r*h+1) % next_modulus
        check(residue % small_modulus == 0, 'lost admitted exponent')
        digit = residue//small_modulus
        r += digit*period
        two_r = two_r*pow(two_period, digit, modulus) % modulus
        check((two_r*h+1) % next_modulus == 0, 'wrong exponent lift')
        two_period = pow(two_period, 3, modulus)
        period, v, small_modulus = 3*period, v+1, next_modulus
        check(v < 5000, 'uncompleted free-gap valuation lift')
    return dict(complete=True, dead=False, tested_levels=v,
                stop_least_r=str(r), small_lifts=small_lifts, payers=payers)


def extended_cycle_grammar(j):
    closure = pumped_closure(j, retain_prefixes=True)
    check(closure['complete'], 'cycle prefix closure incomplete')
    N = N0+P*j
    starts, rows, payers = closure.pop('prefixes'), [], []
    for state, word in starts.items():
        if original_price(state, N+2) < 0:
            continue
        result = final_free_gap(state, j)
        rows.append(dict(prefix=word, result=result))
        for p in result['payers']:
            payers.append(dict(prefix=word, r=p['r'], v=p['v'],
                               word=word+'E'*p['r']+'O'*p['v'],
                               state=p['state']))
    return dict(closure=closure, prefixes=len(starts), rows=rows, payers=payers)


def two_free_gap_first_test(j, first_delay_limit=12):
    """Bound only the first free delay; exhaust the entire second delay.

    This is explicitly a first test, not a full two-variable exclusion.
    """
    closure = pumped_closure(j, retain_prefixes=True)
    check(closure['complete'], 'incomplete seed closure')
    N, n = N0+P*j, N0+P*j+2
    starts = closure.pop('prefixes')
    candidates, immediate = {}, []
    for state, prefix in starts.items():
        if original_price(state, n) < 0:
            continue
        for r in range(first_delay_limit+1):
            even_state = apply_inverse(state, 'E'*r)
            u, c, e = even_state
            max_u = symbolic_v3(u, c, e, n)
            for odds in range(1, max_u+1):
                middle = apply_inverse(even_state, 'O'*odds)
                word = prefix+'E'*r+'O'*odds
                if original_price(middle, n) < 0:
                    immediate.append(word)
                else:
                    candidates.setdefault(middle, word)
    payers, max_lifted = [], 0
    for state, word in candidates.items():
        result = final_free_gap(state, j)
        max_lifted = max(max_lifted, result['tested_levels'])
        for p in result['payers']:
            payers.append(dict(prefix_with_first_gap=word,
                               final_r=p['r'], final_v=p['v'],
                               word=word+'E'*p['r']+'O'*p['v'],
                               state=p['state']))
    return dict(first_delay_limit=first_delay_limit, seed_prefixes=len(starts),
                distinct_middle_states=len(candidates), immediate=immediate,
                payers=payers, max_final_lifted_v=max_lifted,
                complete_second_delay=True, complete_first_delay=False)
