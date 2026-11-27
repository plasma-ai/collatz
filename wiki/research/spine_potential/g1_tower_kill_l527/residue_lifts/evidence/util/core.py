"""Exact word generators, lift checks, and shared optimization-safe checks."""

from tools import Checker

checker = Checker(quiet=True)


def require(condition, message):
    if not checker.check(message, bool(condition)):
        raise RuntimeError(message)


def tm(n):
    return n.bit_count() % 2


def formal(name, n):
    """Formal (d_j, g_j) tapes."""
    if name == "h3":  # g=1, d_j = 1 + ceil(j/3)
        return [(1 + -(-j // 3), 1) for j in range(n)]
    if name == "tm_ramp":  # strict aperiodic ramp, increments 1 + tm(j)
        out, d = [], 2
        for j in range(n):
            out.append((d, 1))
            d += 1 + tm(j)
        return out
    if name == "sqrt_ramp":  # strict ramp, d_j = 2 + j + isqrt(j), g=1
        from math import isqrt

        return [(2 + j + isqrt(j), 1) for j in range(n)]
    if name == "irregular":  # audit word: v_i, e_i = floor(v_i/2), i>=1
        out = []
        for i in range(1, n + 1):
            v = 4 + (i + 1).bit_length() - 1 + tm(i)
            out.append((v, v // 2))
        return out
    if name == "slow_ramp_g2":  # g alternating 1,2; d_j = 2 + floor(j/2)
        return [(2 + j // 2, 1 + (j % 2)) for j in range(n)]
    raise ValueError(name)


def coords(tape, p=3, c=1):
    """S_k, T_k, E_k for k = 0..len(tape)-1 (T_k needs d_k, so last k = n-1)."""
    S, T, E = [0], [0], [0]
    for j in range(len(tape) - 1):
        d, g = tape[j]
        dn = tape[j + 1][0]
        A = (1 << g) - 1
        E.append(p**d * E[-1] + c * A * (1 << T[-1]))
        S.append(S[-1] + d)
        T.append(T[-1] + g + dn)
    return S, T, E



def actual_tape(x, count):
    tape = []
    banks = []
    while x % 2 == 0:
        x //= 2
    for _ in range(count):
        z = x+1
        d = (z & -z).bit_length()-1
        banks.append(z >> d)
        for _ in range(d):
            require(x % 2 == 1, 'actual odd-run parity')
            x = (3*x+1)//2
        g = 0
        while x % 2 == 0:
            x //= 2
            g += 1
        require(g > 0, 'actual positive even gap')
        tape.append((d,g))
    return tape,banks


def lift_checks():
    examples = [(name,formal(name,40),None)
                for name in ('h3','tm_ramp','irregular')]
    for seed in (7,27):
        tape,banks = actual_tape(seed,80)
        examples.append((str(seed),tape,banks))
    out = []
    for name,tape,banks in examples:
        S,T,E = coords(tape)
        rs,qs = [],[]
        for j in range(len(S)):
            modulus = 1 << T[j]
            r = (-E[j]*pow(3**S[j],-1,modulus)) % modulus
            numerator = 3**S[j]*r+E[j]
            require(numerator % modulus == 0, 'least lift is integral')
            q = numerator//modulus
            rs.append(r)
            qs.append(q)
            if S[j]:
                require((q-E[j]*pow(modulus,-1,3**S[j])) % 3**S[j] == 0,
                        'exact ternary quotient class')
            if banks is not None:
                require(3**S[j]*banks[0]+E[j] == modulus*banks[j],
                        'one original actual bank')
                if modulus > banks[0]:
                    require(r == banks[0], 'actual stabilized bank')
        for j in range(len(S)-1):
            modulus = 1 << T[j]
            require((rs[j+1]-rs[j]) % modulus == 0, 'nested dyadic lift')
            c = (rs[j+1]-rs[j])//modulus
            d,g = tape[j]
            dn = tape[j+1][0]
            require(0 <= c < 1 << (g+dn), 'lift digit range')
            require(3**d*(qs[j]+3**S[j]*c)+(1 << g)-1
                    == (1 << (g+dn))*qs[j+1], 'quotient lift recurrence')
        out.append(dict(word=name,cuts=len(S),original_bank=banks[0] if banks else None))
    return out
