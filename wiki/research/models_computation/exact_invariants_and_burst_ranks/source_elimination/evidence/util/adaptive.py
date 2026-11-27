"""Try ternary cancellation through shadow -1 before a forward rank drop.

Finite binary guard tree only. No density or all-stage implication is made.
"""

from fractions import Fraction as F

from .frontier import frontier
from .packets import lift_target
from .stages import c, check


def search(length, extra_bits):
    s, t0, q0 = 3*length+1, 3*length+2, 2*length+1
    guard_bits = s+5
    C0 = 31*pow(9**length, -1, 32) % 32
    residue = (2**s*C0-5) % 2**guard_bits
    carry0 = 5*3**q0-7*2**(t0-1)
    initial_word = 'OOE'*length+'OE'
    pending = [(t0, q0, carry0, residue, initial_word)]
    terminals, hits, examined, cut_leaves = [], [], 0, 0
    while pending:
        t, q, b, r, word = pending.pop()
        if t >= guard_bits+extra_bits:
            terminals.append({'word': word, 'reason': 'depth_cap', 'guard_residue': r,
                              'guard_bits': t})
            continue
        den = 2**t
        branches = [((3**q*r+b)//den)%2] if t < guard_bits else [0, 1]
        for parity in branches:
            rr = r
            if ((3**q*rr+b)//den)%2 != parity:
                check(t >= guard_bits, 'changing fixed source guard')
                rr += den
            rr %= 2**max(guard_bits, t+1)
            if parity:
                examined += 1
                if b+den == 0:
                    terminals.append({'word': word, 'reason': 'forward_ternary_cancellation',
                                      'guard_residue': rr, 'guard_bits': max(guard_bits, t+1)})
                    continue
                ternary = c.valuation(abs(b+den), 3)
                rank_slope = F(3**q, den)*F(2, 3)**ternary
                if rank_slope < F(8, 9):
                    terminals.append({'word': word, 'reason': 'forward_rank_drop_for_large_d',
                                      'guard_residue': rr, 'guard_bits': max(guard_bits, t+1),
                                      'rank_slope': str(rank_slope)})
                    continue
                leaves = frontier(t, b)
                cut_leaves += len(leaves)
                negative_one = [(k, path) for z, k, path in leaves if z == -1]
                if negative_one:
                    k, path = min(negative_one)
                    hits.append({'word': word, 'forward_clock': t, 'forward_odds': q,
                                 'carry': b, 'guard_residue': rr, 'guard_bits': max(guard_bits, t+1),
                                 'inverse_clock': t+1, 'inverse_odds': k+1,
                                 'inverse_path': path+'O',
                                 'destination': '2*3**(d+q-k-1)-1',
                                 'destination_rho': '2**(d+q-k)', 'q_minus_k': q-k,
                                 'forward_rank_slope': str(rank_slope)})
                    continue
            bb = 3*b+den if parity else b
            pending.append((t+1, q+parity, bb, rr, word+('O' if parity else 'E')))
    dispositions = terminals+hits
    weight = sum((F(1, 2**(row['guard_bits']-guard_bits)) for row in dispositions), F())
    check(weight == 1, ('guard_partition_weight', length, weight))
    for row in dispositions:
        value = row['guard_residue']
        for letter in row['word']:
            check((value % 2 == 1) == (letter == 'O'), ('guard_word', length, row))
            value = c.step(value)
    return {'packet_length': length, 'extra_bits': extra_bits,
            'odd_meetings_examined': examined, 'integer_cut_leaves_examined': cut_leaves,
            'binary_guard_partition_weight': str(weight),
            'forks': hits, 'terminals': terminals}


def run():
    rows = [search(length, 6) for length in (3, 4)]
    return rows
