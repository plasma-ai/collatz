"""Exact literal words and complete finite histories; no discovery inputs."""

from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise ValueError(message)


def v2(n):
    require(n > 0, 'valuation requires a positive integer')
    return (n & -n).bit_length()-1


def bits(word):
    return tuple(map(int, word))


def affine(word, multiplier=3, sign=1):
    deposit = 0
    odd = 0
    prices = []
    for time, p in enumerate(word, 1):
        require(p in (0, 1), 'binary parity letter')
        deposit = multiplier**p*deposit+sign*p*2**(time-1)
        odd += p
        prices.append(F(multiplier**odd, 2**time))
    return odd, len(word), deposit, prices


def literal(n, word, multiplier=3, sign=1):
    require(n > 0, 'ordinary positive source')
    x = n
    for p in word:
        require(x % 2 == p, 'actual parity differs from prescribed word')
        x = (multiplier**p*x+sign*p)//2
        require(x > 0, 'positive literal history')
    return x


def odd_word(n, count):
    require(n > 0 and n % 2 == 1, 'positive odd source')
    exponents = []
    for _ in range(count):
        z = 3*n+1
        a = v2(z)
        exponents.append(a)
        n = z >> a
    return n, exponents


def expand(exponents):
    return tuple(p for a in exponents for p in [1]+[0]*(a-1))


def history(n, multiplier=3, sign=1, cap=10000):
    x = n
    price = F(1)
    odd = 0
    rows = []
    positions = {}
    while x not in positions:
        require(len(rows) < cap, 'unresolved finite history cap')
        positions[x] = len(rows)
        rows.append((x, price, odd))
        p = x % 2
        x = (multiplier**p*x+sign*p)//2
        price *= F(multiplier**p, 2)
        odd += p
    return rows, (x, price, odd), positions


def first_meeting(n, m):
    original, _, locations = history(n)
    competitor, _, _ = history(m)
    for time, (value, gain, count) in enumerate(competitor):
        if value in locations:
            t = locations[value]
            _, price, k = original[t]
            return dict(original=n, competitor=m, endpoint=value,
                        original_steps=t, competitor_steps=time,
                        odd_excess=count-k, time_excess=time-t,
                        ratio=str(gain/price))
    raise ValueError('no actual meeting in complete finite histories')


def family_words(parts, r):
    return tuple(bits(parts['prefix_'+side]+parts['cycle_'+side]*r
                      +parts['suffix_'+side])
                 for side in ('original', 'competitor'))


def family_fixture(parts, r):
    w, v = family_words(parts, r)
    k, length, cw, pw = affine(w)
    kv, lv, cv, pv = affine(v)
    require((k, length) == (21+2*r, 32+3*r) == (kv, lv), 'word counts')
    require(cv-cw == 4*3**k, 'all-r deposit identity at this parameter')
    require(min(pw) > 1 and min(pv) > 1, 'all nonempty prefix prices')
    modulus = 2**length
    n = (-cw*pow(3**k, -1, modulus)) % modulus
    require(n > 4 and v2(n+1) == 8 and v2(n-3) == 2, 'positive source guard')
    require(v2(59049*n+69545) == 16+3*r, 'fixed-source valuation')
    endpoint = literal(n, w)
    require(literal(n-4, v) == endpoint, 'literal equal-price merger')
    odd_n = n+modulus*(1-endpoint % 2)
    odd_endpoint, ew = odd_word(odd_n, k)
    other_endpoint, ev = odd_word(odd_n-4, k)
    require(odd_endpoint == other_endpoint and odd_endpoint % 2 == 1,
            'ordinary odd common endpoint')
    require(expand(ew) == w and expand(ev) == v and sum(ew) == sum(ev) == length,
            'actual odd valuations reconstruct both words')
    divisible_n = n+modulus*((-n)*pow(modulus, -1, 3) % 3)
    z = (2*divisible_n-9)//3
    require(z > 0 and z % 2 == 1 and (3*z+1)//2 == divisible_n-4,
            'strictly paid ordinary predecessor')
    require(v2(z+1) == 3, 'no immediate repeated packet')
    return dict(r=r, n_residue=n, modulus=modulus, k=k, length=length,
                C_original=cw, C_competitor=cv, price=str(pw[-1]),
                min_prices=[str(min(pw)), str(min(pv))],
                endpoint=endpoint, odd_source=odd_n, odd_endpoint=odd_endpoint,
                odd_words=[ew, ev])


def positive_v(tape):
    p = 1
    deposit = 0
    q = 1
    for digit in tape:
        deposit = 243*deposit+(106+digit)*q
        p *= 243
        q *= 128
    residue = (-deposit*pow(p, -1, q)) % q
    return residue if residue > 0 else q


def ge_run(v, count):
    digits = []
    for _ in range(count):
        digit = (-(243*v+106)) % 128
        if digit > 1:
            break
        digits.append(digit)
        v = (243*v+106+digit)//128
    return tuple(digits), v


def attach_ge(parts, r, blocks, source_mod3):
    row = family_fixture(parts, r)
    k = row['k']
    modulus = row['modulus']
    endpoint = row['endpoint']
    require(endpoint % 3 == 2, 'endpoint ternary class')
    mod3 = 3**(k-1)
    v3 = ((endpoint-41)//3*pow(16, -1, mod3)) % mod3
    tape = tuple(i % 2 for i in range(blocks))
    mod2 = 128**blocks
    v2class = positive_v(tape)
    v = v2class+mod2*((v3-v2class)*pow(mod2, -1, mod3) % mod3)
    period = mod2*mod3
    for _ in range(10):
        target = 48*v+41
        require((target-endpoint) % 3**k == 0, 'fixed ternary endpoint class')
        n = row['n_residue']+modulus*((target-endpoint)//3**k)
        if n > 4 and n % 3 == source_mod3:
            break
        v += period
    else:
        raise ValueError('positive CRT source class not reached')
    w, other = family_words(parts, r)
    require(literal(n, w) == literal(n-4, other) == target, 'unchanged paired words')
    head, exponent = odd_word(target, 1)
    require(exponent == [2] and head == 36*v+31, 'actual exponent-two entry')
    require(ge_run(v, blocks)[0] == tape, 'literal prescribed GE digits')
    h, _, positions = history(n)
    h2, _, _ = history(n-4)
    entry = row['length']+2
    require(h[entry][0] == head and h[entry] == h2[entry], 'complete entry counts')
    require(all(price > 1 for _, price, _ in h[1:entry+7*blocks+1]),
            'prefix prices through the finite GE tail')
    meeting = first_meeting(n, n-4)
    require(F(meeting['ratio']) == 1, 'full equality at first meeting')
    paid = None
    if source_mod3 == 0:
        paid = first_meeting(n, (2*n-9)//3)
        require(F(paid['ratio']) == F(3, 2), 'full strict ratio')
    require(1 in positions, 'complete finite original reaches one')
    return dict(r=r, blocks=blocks, source_mod3=source_mod3, n=n, m=n-4,
                v=v, head=head, entry_steps=entry, entry_odd=k+1,
                entry_price=str(h[entry][1]), first_one=positions[1],
                tie_meeting=meeting, paid_meeting=paid)
