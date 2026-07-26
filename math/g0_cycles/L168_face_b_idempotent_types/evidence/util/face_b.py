"""Window algebra and the idempotent run-type miner for L168.

Exactness: Python big-int arithmetic end to end; the only rational
object is the i.i.d.-parity null expectation, carried in exact
fractions.Fraction. Drift signs are exact integer compares (3^o vs
2^L for the asymptotic sign, x_{i+L} vs x_i for the realized sign).
Floats never enter a mined statistic.

Conventions (the claim page and _proof.md carry the statements):
- Honest 2-branch map T(n) = (3n+1)/2 for n odd, n/2 for n even;
  twin T'(n) = (3n-1)/2 for n odd, n/2 for n even.
- A window is a parity word w of length L, realized on exactly one
  residue class mod 2^L, canonical representative r in [0, 2^L).
- Affine action on the class: T^L(r + q*2^L) = 3^o q + d, with
  o = #odd steps and d = T^L(r) >= 0.
- Occurrence extraction at orbit position (i, L):
  r = x_i mod 2^L, q = x_i >> L, d = x_{i+L} - 3^o q.
- Squaring (the word repeated, always realized as a class):
  q0 = 3^{-o}(r - d) mod 2^L canonical in [0, 2^L),
  r2 = r + q0*2^L, e = (3^o q0 + d - r)/2^L in Z>=0, d2 = 3^o e + d.
- Run-type at level kappa (defined for L >= kappa >= 3):
  type_kappa = (r mod 2^kappa, 3^o mod 2^kappa, d mod 2^kappa,
  [3^o > 2^L]); w is idempotent at level kappa iff
  type_kappa(ww) = type_kappa(w).
"""

from fractions import Fraction
from math import comb

from tools import t_step


def t_honest(n):
    """One honest 2-branch step T."""
    return t_step(n)


def t_twin(n):
    """One twin (3n-1) step T'."""
    return t_step(n, b=-1)


def _twin_cycle_members():
    """Union of the member sets of the three known twin cycles,
    derived by iteration from their least members (1, 5, 17)."""
    members = set()
    for seed in (1, 5, 17):
        x, cyc = t_twin(seed), {seed}
        while x != seed:
            cyc.add(x)
            x = t_twin(x)
        members |= cyc
    return frozenset(members)


TWIN_CYCLE_MEMBERS = _twin_cycle_members()


def orbit_values(n0, twin=False, cap=10**6):
    """Exact iterates x_0..x_n; x_n = first hit of 1 (T) or first
    entry into a known twin cycle (T'). Mining uses only this
    pre-cycle segment, so start values are pairwise distinct (the
    dedup discipline). Raises on cap trip -- never silent."""
    stop = TWIN_CYCLE_MEMBERS if twin else frozenset((1,))
    stepper = t_twin if twin else t_honest
    vals = [n0]
    while vals[-1] not in stop:
        if len(vals) > cap:
            raise RuntimeError(
                f'orbit cap {cap} tripped at n0 bit length '
                f'{n0.bit_length()} (twin={twin})')
        vals.append(stepper(vals[-1]))
    return vals


def ord3(kappa):
    """Multiplicative order of 3 mod 2^kappa, computed honestly by
    iteration (the 2^{kappa-2} closed form is a checked assertion in
    main.py, never assumed here)."""
    assert kappa >= 3
    m, p, o = 1 << kappa, 3 % (1 << kappa), 1
    while p != 1:
        p = 3 * p % m
        o += 1
    return o


def extract(values, i, L, o):
    """Exact window data (L, o, r, d) at occurrence (i, L)."""
    r = values[i] & ((1 << L) - 1)
    d = values[i + L] - 3**o * (values[i] >> L)
    assert d >= 0, 'extraction bug: d = T^L(r) must be >= 0'
    return L, o, r, d


def square(L, o, r, d):
    """Exact squaring update; returns (2L, 2o, r2, d2, e)."""
    m, p = 1 << L, 3**o
    q0 = (r - d) * pow(p, -1, m) % m
    num = p * q0 + d - r
    assert num >= 0 and num % m == 0, 'squaring bug: e not in Z>=0'
    e = num // m
    return 2 * L, 2 * o, r + q0 * m, p * e + d, e


def type_key(L, o, r, d, kappa):
    """Run-type at level kappa; requires L >= kappa. The asymptotic
    drift sign is exact: 3^o > 2^L iff L < bit_length(3^o)."""
    assert L >= kappa
    mask = (1 << kappa) - 1
    return (r & mask, 3**o % (1 << kappa), d & mask,
            L < (3**o).bit_length())


def idempotent(L, o, r, d, kappa, ordk=None):
    """Characterization-based test: 2^{kappa-2} | o AND 2^kappa | e."""
    if o % (ordk if ordk else ord3(kappa)):
        return False
    e = square(L, o, r, d)[4]
    return e & ((1 << kappa) - 1) == 0


def stability_depth(L, o, r, d, kappa, max_depth=3):
    """Largest j <= max_depth with type(w^{2^j}) == type(w), computed
    honestly by iterated exact squaring (no lemma shortcut)."""
    t0, cur, depth = type_key(L, o, r, d, kappa), (L, o, r, d), 0
    for _ in range(max_depth):
        cur = square(*cur)[:4]
        if type_key(*cur, kappa) != t0:
            break
        depth += 1
    return depth


def mine_orbit(values, kappa, L_max, big_x_bits=20):
    """Mine one pre-cycle orbit segment for idempotent run-types.

    Protocol: for each (i, L), L in [kappa, L_max], i + L <= n,
    filter on ord3(kappa) | o and o > 0; keep survivors with
    asymptotic-positive OR realized-nonneg drift; keep those
    idempotent at level kappa; aggregate per type.

    Returns (types, totals). types: type_key -> stats dict with
      raw        occurrences (i, L)
      i_set      distinct start indices (== distinct start values)
      rn_raw     realized-nonneg (x_{i+L} >= x_i) occurrences
      rn_i       distinct starts among those
      ap_raw     asymptotic-positive occurrences
      rn_big     realized-nonneg occurrences with x_i >= 2^big_x_bits
      st2, st3   occurrences with squaring-stability depth >= 2, 3
      example    first occurrence (i, L, o)
    """
    n = len(values) - 1
    ones = [0] * (n + 1)
    for i in range(n):
        ones[i + 1] = ones[i] + (values[i] & 1)
    ordk = ord3(kappa)
    mask = (1 << kappa) - 1
    # Exact asymptotic-drift table: 3^o > 2^L iff L < bl3[o].
    bl3 = [(3**o).bit_length() for o in range(L_max + 1)]
    pow3 = [3**o for o in range(L_max + 1)]
    types = {}
    totals = {'steps': n, 'raw': 0, 'rn_raw': 0, 'ap_raw': 0}
    for i in range(n):
        xi = values[i]
        big = xi.bit_length() > big_x_bits
        for L in range(kappa, min(L_max, n - i) + 1):
            o = ones[i + L] - ones[i]
            if o == 0 or o % ordk:
                continue
            ap = L < bl3[o]
            rn = values[i + L] >= xi
            if not (ap or rn):
                continue
            r = xi & ((1 << L) - 1)
            d = values[i + L] - pow3[o] * (xi >> L)
            assert d >= 0, 'extraction bug: d = T^L(r) must be >= 0'
            e = square(L, o, r, d)[4]
            if e & mask:
                continue
            key = (r & mask, pow3[o] & mask, d & mask, ap)
            st = types.get(key)
            if st is None:
                st = types[key] = {
                    'raw': 0, 'i_set': set(), 'rn_raw': 0, 'rn_i': set(),
                    'ap_raw': 0, 'rn_big': 0, 'st2': 0, 'st3': 0,
                    'example': (i, L, o)}
            st['raw'] += 1
            st['i_set'].add(i)
            totals['raw'] += 1
            if rn:
                st['rn_raw'] += 1
                st['rn_i'].add(i)
                totals['rn_raw'] += 1
                if big:
                    st['rn_big'] += 1
            if ap:
                st['ap_raw'] += 1
                totals['ap_raw'] += 1
            sd = stability_depth(L, o, r, d, kappa)
            if sd >= 2:
                st['st2'] += 1
            if sd >= 3:
                st['st3'] += 1
    return types, totals


def max_multiplicity(types):
    """Max distinct-start realized-nonneg multiplicity over the mined
    types, with its argmax key (claims cite distinct-start counts)."""
    best, arg = 0, None
    for key, st in types.items():
        if len(st['rn_i']) > best:
            best, arg = len(st['rn_i']), key
    return best, arg


def null_expected_raw_a(kappa, n, L_max):
    """Exact i.i.d.-parity expectation of the RAW branch-A count over
    an n-step segment: windows with ord3(kappa) | o, o > 0,
    3^o > 2^L, and the e-condition modeled uniform mod 2^kappa (the
    e-uniformity is a stated heuristic, not a theorem; empirically
    valid only for kappa >= 6). The realized-drift branch B is not
    modeled."""
    ordk = ord3(kappa)
    tot = Fraction(0)
    for L in range(kappa, min(L_max, n) + 1):
        s = Fraction(0)
        for o in range(ordk, L + 1, ordk):
            if (3**o).bit_length() > L:
                s += Fraction(comb(L, o), 1 << L)
        tot += (n - L + 1) * s
    return tot / (1 << kappa)
