"""Exact expanding packet exits and a bounded symbolic inverse-fork screen."""

from fractions import Fraction as F
from .stages import c, check, rho, induced, inverse_core


def lift_target(bits, target):
    check(target % 8 == 3, 'target must be in the odd-exponent image')
    exponent = 1
    for k in range(3, bits):
        modulus = 2**(k+1)
        if pow(3, exponent, modulus) != target % modulus:
            exponent += 2**(k-2)
        check(pow(3, exponent, modulus) == target % modulus, ('lift', k))
    return exponent


def run():
    packet_rows = []
    for length in (3, 4):
        s = 3*length+1
        C_residue = (31*pow(9**length, -1, 32)) % 32
        D = lift_target(s+5, 2**s*C_residue-5)
        n = 3**D
        check(c.valuation(n+5, 2) == s, ('exact_reserve', length))
        C = (n+5)//2**s
        U = 9**length*C
        check(U % 32 == 31, ('exit_guard', length))
        state = start = c.pi(n)
        for _ in range(length):
            state, _ = induced(state)
            check(state is not None, ('unexpected_absorption', length))
        target = (2, (3*U-5)//8)
        check(state == target and c.region(state) == 'D', ('exit_address', length))
        check(rho(state) > rho(start), ('paid_exit', length))
        check(inverse_core(state) is None, ('inverse_D_exit', length))
        check(2*rho(state) == 3*9**length*C-5, ('exit_rho', length))
        packet_rows.append({'packet_length': length, 'D': D, 'n_bits': n.bit_length(),
                            'source_guard_modulus_bits': s+5,
                            'C_residue_mod_32': C_residue,
                            'asymptotic_rho_ratio': str(F(3*9**length, 4*8**length)),
                            'actual_rho_increases': True, 'inverse_D_at_exit': False})

    symbolic_rows = []
    for length in range(3, 17):
        A = 3**(2*length+1)
        B = 5*(A-2**(3*length+1))
        den = 2**(3*length+4)
        candidates = []
        for i, factor in ((1, 6), (2, 4)):
            for ell in range(1, 129):
                an = 2**ell*factor*A
                bn = 2**ell*(factor*B-den)+den
                if bn == 0:
                    candidates.append({'i': i, 'ell': ell, 'constant_zero': True})
                    continue
                J = c.valuation(abs(bn), 3)
                if not J:
                    continue
                # Exact for D+v3(an)>J, a stated source-family restriction.
                slope = F(2**J*an, 3**J*den)
                intercept = F(2**J*bn, 3**J*den)
                if slope < 1:
                    candidates.append({'i': i, 'ell': ell, 'J': J,
                                       'slope': str(slope), 'intercept': str(intercept)})
        symbolic_rows.append({'packet_length': length, 'inverse_ell_cap': 128,
                              'contracting_candidates': candidates})
    result = {'scope': 'The guarded packet family is exact. The inverse-fork screen is bounded and is not a no-go theorem.',
              'packet_exit_examples': packet_rows, 'symbolic_inverse_screen': symbolic_rows}
    return result
