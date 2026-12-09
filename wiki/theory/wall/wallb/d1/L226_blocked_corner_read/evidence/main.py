"""Machine evidence for L226 (structure read: the blocked-corner
family under R_A1).

Self-contained: the chain machinery, the D3 evaluator with its
certified stopping rule, and the exact response comparator are
re-derived here (the evaluator convention is L194's; its soundness
certificate 3^3 < 2^5 is checked below). Exact integer arithmetic in
every verdict path.

Legs (replay range t = 1..10 full / 1..5 quick, plus the t = 87
structural member in both modes):

F1  source chain (c = -1, class (4, 2t+8)): v_0 = (2^(2t+5)+1)/3
    integral and odd, forward relation 3 v_i + c = 2^(e_i) v_(i+1)
    with EXACT letters (e_i = v_2(3 v_i + c)), word (2t+5, 1, 1, 1)
    riding the 1-loop, margin identity 3^4 v_0 + c nu = 2^E with the
    chain numerator nu = sum_i 3^(r-1-i) 2^(s_i) = 27 + 608*2^(2t).
F2  partner chain (c = +1, class (4, 2t+35)): word (2t, 1, 8, 26)
    realized with the t-uniform fixed tail (v_3, v_2, v_1) =
    (22369621, 1908874325, 1272582883), exact letters, margin
    identity, nu* = 27 + 527*2^(2t).
F3  Phi-image of the source (last letter +3^(r-1) = +27): word
    (2t+5, 1, 1, 28), SAME numerator nu (last-letter independence),
    partner's class (4, 2t+35), realized as a c = +1 chain.
F4  undercut: nu* < nu with gap = 3^4 2^(2t) EXACT and
    v_2(nu - nu*) = 2t (residue-match depth); blocked read: Phi adds
    27 to the last letter and letters are >= 1, so a Phi-preimage of
    the partner needs last letter 26 - 27 < 1 — outside the shift
    isomorphism's range (26 <= 27), while the partner IS realized.
F5  C2'a residue bookkeeping on all three chains: nu == c 2^E
    (mod 3^4) at every t (consumed invariant, checked never derived).
P1  last-letter parity (the Lemma-P sign-decoder channel): e_3 = 1
    odd at c = -1; e_3 = 26 and 28 even at c = +1.
S1  germ coordinates of v_0: v_2(v_0 + 1) = 2 and v_2(v_0 - 1) = 1
    (shallow for every t) while v_2(3 v_0 - 1) = 2t + 5 (the depth
    lives at the mirror germ arrival).
S2  the T-orbit staircase: T(v_0) = 2^(2t+4) + 1; odd values
    x_j = 3^j 2^(2t+4-2j) + 1 for j = 0..t+1 with v_2(x_j + 1) = 1
    (germ-quiet) and 4 x_(j+1) = 3 x_j + 1 exactly; presents
    3 v_2(x+1) <= 6 on the span, = 6 only at v_0.
S3  W2(i) back-propagation identity, machine-checked at every t:
    D3(v_0) = max(6, D3(bottom) - 2 jend), bottom = 4*3^(t+1) + 1
    the last staircase odd value, jend its T-index from v_0.
S4  span response strictly negative: 24 Delta log2 x + 5 Delta D3
    < 0 from v_0 to bottom by exact integer comparison.

Runtime: --quick < 1 s (92 checks, t = 1..5 + 87); full < 1 s
(167 checks, t = 1..10 + 87). Exit 0 = all checks pass.
"""

import sys

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L226 (blocked-corner structure read): chain replay, '
    'Phi transport and undercut, C2\'a bookkeeping, parity channel, '
    'germ shallowness, staircase, W2(i) identity, span response.'
).parse_args()
checker = Checker()

TS = ([1, 2, 3, 4, 5] if arguments.quick else list(range(1, 11))) + [87]
FIXED_TAIL = (1272582883, 1908874325, 22369621)   # (v_1, v_2, v_3)
R = 4                                             # chain length


def check(label, ok):
    checker.check(label, ok)


def t_map(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def d3(x):
    """D3(x) = max_{k>=0} (3 v_2(T^k(x)+1) - 2k), certified stopping
    rule (dominated once 2^(best + 2k) >= (cur+1)^3, soundness
    3^3 < 2^5); raises at its cap, never returns a cap artifact."""
    cur, k = x, 0
    best = 3 * v2(cur + 1)
    for _ in range(40 * (3 * x.bit_length() + 20)):
        exponent = best + 2 * k
        if exponent >= 0 and (1 << exponent) >= (cur + 1) ** 3:
            return best
        cur = t_map(cur)
        k += 1
        best = max(best, 3 * v2(cur + 1) - 2 * k)
    raise RuntimeError('d3 stopping cap exhausted')


def response_sign(x0, xK, dd3):
    """Sign of 24 Delta log2 x + 5 Delta D3: exact integer compare
    x_K^24 2^(5 dd3) vs x_0^24."""
    shift = 5 * dd3
    lhs, rhs = xK ** 24, x0 ** 24
    if shift >= 0:
        lhs <<= shift
    else:
        rhs <<= -shift
    return (lhs > rhs) - (lhs < rhs)


def chain_letters(v0, c, r):
    """Forward INTO-1 chain from v_0 under 3 v_i + c = 2^(e_i) v_(i+1)
    with exact letters e_i = v_2(3 v_i + c); returns (word, values)
    with values = (v_0, ..., v_r)."""
    vs, word = [v0], []
    for _ in range(r):
        numerator = 3 * vs[-1] + c
        e = v2(numerator)
        word.append(e)
        vs.append(numerator >> e)
    return tuple(word), tuple(vs)


def nu_of(word, r):
    """Chain numerator nu = sum_i 3^(r-1-i) 2^(s_i), s_i the partial
    letter sums (s_0 = 0)."""
    total, s = 0, 0
    for i, e in enumerate(word):
        total += 3 ** (r - 1 - i) * (1 << s)
        s += e
    return total


def leg_family(t):
    two2t = 1 << (2 * t)
    # F1 source (c = -1).
    src_v0, remainder = divmod((1 << (2 * t + 5)) + 1, 3)
    check(f'F1 [t={t}] source v_0 = (2^(2t+5)+1)/3 integral and odd',
          remainder == 0 and src_v0 % 2 == 1)
    src_word, src_vs = chain_letters(src_v0, -1, R)
    check(f'F1 [t={t}] source word (2t+5, 1, 1, 1) with exact letters, '
          'riding the 1-loop into v_4 = 1',
          src_word == (2 * t + 5, 1, 1, 1) and src_vs[1:] == (1, 1, 1, 1)
          and all(v % 2 == 1 for v in src_vs))
    src_nu = nu_of(src_word, R)
    src_E = sum(src_word)
    check(f'F1 [t={t}] source margin identity 3^4 v_0 - nu = 2^E at '
          f'class (4, {2 * t + 8}), nu = 27 + 608*2^(2t)',
          3 ** 4 * src_v0 - src_nu == 1 << src_E
          and src_E == 2 * t + 8 and src_nu == 27 + 608 * two2t)
    # F2 partner (c = +1).
    v1, v2_, v3 = FIXED_TAIL
    par_v0, remainder = divmod(v1 * two2t - 1, 3)
    check(f'F2 [t={t}] partner v_0 = (2^(2t) v_1 - 1)/3 integral and '
          'odd (t-uniform tail realizes at every t)',
          remainder == 0 and par_v0 % 2 == 1)
    par_word, par_vs = chain_letters(par_v0, +1, R)
    check(f'F2 [t={t}] partner word (2t, 1, 8, 26) with exact letters, '
          'fixed tail (v_1, v_2, v_3) = (1272582883, 1908874325, '
          '22369621), v_4 = 1',
          par_word == (2 * t, 1, 8, 26)
          and par_vs[1:] == (v1, v2_, v3, 1)
          and all(v % 2 == 1 for v in par_vs))
    par_nu = nu_of(par_word, R)
    par_E = sum(par_word)
    check(f'F2 [t={t}] partner margin identity 3^4 v_0 + nu* = 2^E at '
          f'class (4, {2 * t + 35}), nu* = 27 + 527*2^(2t)',
          3 ** 4 * par_v0 + par_nu == 1 << par_E
          and par_E == 2 * t + 35 and par_nu == 27 + 527 * two2t)
    # F3 Phi-image of the source: last letter 1 -> 1 + 27 = 28.
    img_word = src_word[:-1] + (src_word[-1] + 27,)
    img_nu = nu_of(img_word, R)
    img_E = sum(img_word)
    img_v0, remainder = divmod((1 << img_E) - img_nu, 3 ** 4)
    img_check_word, img_vs = (chain_letters(img_v0, +1, R)
                              if remainder == 0 else (None, None))
    check(f'F3 [t={t}] Phi-image (2t+5, 1, 1, 28): SAME numerator nu '
          '(last-letter independence), partner class, realized as a '
          'c = +1 chain with exact letters',
          remainder == 0 and img_nu == src_nu and img_E == par_E
          and img_check_word == img_word and img_vs[-1] == 1
          and all(v % 2 == 1 for v in img_vs))
    # F4 undercut + blocked read.
    check(f'F4 [t={t}] undercut: nu* < nu with gap 3^4 2^(2t) EXACT '
          'and residue-match depth v_2(nu - nu*) = 2t',
          par_nu < src_nu and src_nu - par_nu == 3 ** 4 * two2t
          and v2(src_nu - par_nu) == 2 * t)
    # F5 C2'a bookkeeping.
    check(f'F5 [t={t}] C2\'a residues nu == c 2^E (mod 81) on all '
          'three chains',
          src_nu % 81 == (-(1 << src_E)) % 81
          and par_nu % 81 == (1 << par_E) % 81
          and img_nu % 81 == (1 << img_E) % 81)
    # P1 parity channel.
    check(f'P1 [t={t}] last-letter parity = sign: e_3 = 1 odd at '
          'c = -1; 26 and 28 even at c = +1',
          src_word[-1] % 2 == 1 and par_word[-1] % 2 == 0
          and img_word[-1] % 2 == 0)
    return src_v0


def leg_structure(t, src_v0):
    # S1 germ coordinates.
    check(f'S1 [t={t}] germ shallowness: v_2(v_0+1) = 2, '
          f'v_2(v_0-1) = 1, mirror arrival v_2(3 v_0 - 1) = 2t+5',
          v2(src_v0 + 1) == 2 and v2(src_v0 - 1) == 1
          and v2(3 * src_v0 - 1) == 2 * t + 5)
    # S2 staircase.
    stair = [3 ** j * (1 << (2 * t + 4 - 2 * j)) + 1
             for j in range(t + 2)]
    check(f'S2 [t={t}] T(v_0) = 2^(2t+4) + 1 and 4 x_(j+1) = 3 x_j + 1 '
          'exactly down the staircase',
          t_map(src_v0) == stair[0]
          and all(4 * stair[j + 1] == 3 * stair[j] + 1
                  for j in range(t + 1)))
    check(f'S2 [t={t}] germ-quiet: v_2(x_j + 1) = 1 at every staircase '
          'point; presents 3 v_2(x+1) <= 6 on the span, = 6 only at '
          'v_0',
          all(v2(x + 1) == 1 for x in stair)
          and 3 * v2(src_v0 + 1) == 6)
    # S3 + S4: walk the T-orbit from v_0 to the staircase bottom.
    bottom = stair[-1]
    xs, cur = [src_v0], src_v0
    while cur != bottom:
        cur = t_map(cur)
        xs.append(cur)
    jend = len(xs) - 1
    d_v0, d_bottom = d3(src_v0), d3(bottom)
    check(f'S3 [t={t}] W2(i) back-propagation identity: D3(v_0) == '
          f'max(6, D3(bottom) - 2*jend) with jend = {jend}',
          d_v0 == max(6, d_bottom - 2 * jend))
    check(f'S4 [t={t}] span response v_0 -> bottom strictly negative '
          '(exact integer comparison)',
          response_sign(src_v0, bottom, d_bottom - d_v0) < 0)


def main():
    check('soundness certificate 3^3 < 2^5 (D3 stopping rule) and '
          'fixed-tail backward derivation from v_4 = 1: (2^26 - 1)/3, '
          '(2^8 v_3 - 1)/3, (2 v_2 - 1)/3',
          3 ** 3 < 2 ** 5
          and (2 ** 26 - 1) // 3 == FIXED_TAIL[2]
          and (2 ** 8 * FIXED_TAIL[2] - 1) // 3 == FIXED_TAIL[1]
          and (2 * FIXED_TAIL[1] - 1) // 3 == FIXED_TAIL[0]
          and (2 ** 26 - 1) % 3 == 0
          and (2 ** 8 * FIXED_TAIL[2] - 1) % 3 == 0
          and (2 * FIXED_TAIL[1] - 1) % 3 == 0)
    for t in TS:
        src_v0 = leg_family(t)
        leg_structure(t, src_v0)
    check('structural member t = 87: source v_0 >= 176 bits',
          (((1 << (2 * 87 + 5)) + 1) // 3).bit_length() >= 176)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
