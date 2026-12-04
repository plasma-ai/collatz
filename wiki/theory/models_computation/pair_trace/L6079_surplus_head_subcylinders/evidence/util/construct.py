"""Construct and replay full surplus-count heads on selected source cylinders."""
from fractions import Fraction as F
from support import info, source, replay, require

def inverse_residue_head(q, P):
    """Consume P fixed ternary digits; keep a nonzero next residue."""
    r = q % 3 ** P
    rev = ''
    packets = []
    for p in range(P, 0, -1):
        require(r % 3, 'r % 3')
        e = 0 if r % 3 == 2 else 1
        rr = (2 ** (e + 1) * r - 1) // 3
        if p > 1 and rr % 3 == 0:
            e += 2
            rr = (2 ** (e + 1) * r - 1) // 3
        require(e <= 3 and (2 ** (e + 1) * r - 1) % 3 == 0, 'e <= 3 and (2 ** (e + 1) * r - 1) % 3 == 0')
        if p > 1:
            require(rr % 3, 'rr % 3')
        rev += '0' * e + '1'
        packets.append(e)
        r = rr % 3 ** (p - 1)
    return (rev[::-1], packets)

def construct(s):
    U = '110' * 3 + '101' * s
    N, O, C = info(U)
    n0 = source(U + '110110')
    x0 = replay(n0, U)
    require((x0 - 15) % 4 == 0, '(x0 - 15) % 4 == 0')
    b0 = (x0 - 15) // 4
    v, packets = inverse_residue_head(b0, O)
    M, P, D = info(v)
    require(P == O, 'P == O')
    num = 2 ** M * b0 - D
    require(num % 3 ** O == 0, 'num % 3 ** O == 0')
    y00 = num // 3 ** O
    require(y00 > 0 and replay(y00, v) == b0, 'y00 > 0 and replay(y00, v) == b0')
    Delta = M - N - 2
    K = 2 * max(Delta, 0) + 4
    mod = 3 ** K
    coeff = 2 ** (M + 4)
    tau = -(y00 + 1) * pow(coeff, -1, mod) % mod
    n = n0 + 2 ** (N + 6) * tau
    y0 = y00 + coeff * tau
    require((y0 + 1) % mod == 0, '(y0 + 1) % mod == 0')
    a = 2 ** K * ((y0 + 1) // mod) - 1
    n_step = 2 ** (N + 6) * mod
    a_step = 2 ** K * coeff
    require(2 * a_step < n_step, '2 * a_step < n_step')
    if a >= n:
        t = (a - n) // (n_step - a_step) + 1
        tau += mod * t
        n += n_step * t
        y0 += coeff * mod * t
        a += a_step * t
    require(0 < a < n, '0 < a < n')
    require(0 <= tau < mod and n < 2 ** (N + 6) * mod, '0 <= tau < mod and n < 2 ** (N + 6) * mod')
    x = replay(n, U)
    b = (x - 15) // 4
    require((x - 15) % 4 == 0 and b == b0 + 16 * 3 ** O * tau, '(x - 15) % 4 == 0 and b == b0 + 16 * 3 ** O * tau')
    full_head = '1' * K + v
    MM, PP, DD = info(full_head)
    require(PP == O + K and MM == M + K, 'PP == O + K and MM == M + K')
    require(2 ** MM * b - DD == 3 ** PP * a, '2 ** MM * b - DD == 3 ** PP * a')
    require(replay(a, full_head) == b, 'replay(a, full_head) == b')
    comparison_num = -11 * 2 ** (MM - 1) - DD
    require(comparison_num % 3 ** (2 * s) == 0 and comparison_num % 3 ** (2 * s + 1) != 0, 'comparison_num % 3 ** (2 * s) == 0 and comparison_num % 3 ** (2 * s + 1) != 0')
    comparison_r = PP - 2 * s
    require(comparison_r == K + 6, 'comparison_r == K + 6')
    require(2 ** (max(Delta, 0) + K + 1) < 3 ** K, '2 ** (max(Delta, 0) + K + 1) < 3 ** K')
    ratio = F(3 ** O * 2 ** MM, 2 ** (N + 2) * 3 ** PP)
    require(0 < ratio < F(1, 2), '0 < ratio < F(1, 2)')
    return dict(s=s, N=N, O=O, base_M=M, base_P=P, Delta=Delta, surplus_K=K, formal_comparison_denominator_power=comparison_r, full_M=MM, full_P=PP, source_bits=n.bit_length(), donor_bits=a.bit_length(), endpoint_bits=b.bit_length(), slope_numerator_hex=hex(ratio.numerator), slope_denominator_hex=hex(ratio.denominator), original_source_hex=hex(n), incoming_source_hex=hex(a), shadow_endpoint_hex=hex(b), tau_hex=hex(tau), head=full_head, original_prefix=U, extra_binary_guard='110110', source_scope='chosen tau modulo 3^K; NOT every fixed original source')
