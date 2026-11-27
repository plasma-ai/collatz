"""Independent source-bounded evaluation and controls for the height envelope."""

from fractions import Fraction


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def point_after_odds(start, count, multiplier=3, sign=1):
    x, odds, time = start, 0, 0
    word = []
    while odds < count:
        bit = x % 2
        word.append(str(bit))
        x = (multiplier*x+sign)//2 if bit else x//2
        odds += bit
        time += 1
        need(x > 0, "control left positive integers")
    return Fraction((2**time)*x, multiplier**count), x, time, "".join(word)


def envelope(count):
    # The orbit of 27 is just a competing upper bound, never a lower bound.
    candidates = [(point_after_odds(n, count)[0], n) for n in [1, 3, 7, 27, 31]]
    upper, _ = min(candidates)
    limit = upper.numerator // upper.denominator
    best, source = min((point_after_odds(n, count)[0], n)
                       for n in range(1, limit+1))
    return best, source, limit


def run(layers):
    """Compare with freshly computed Bellman rows, never a cached verdict."""
    checks = 0
    rows = []
    for count in range(1, 42):
        value, source, limit = envelope(count)
        rows.append(dict(o=count, B=str(value), source=source,
                         finite_source_cutoff=limit))
        if count <= len(layers):
            need(value == Fraction(layers[count-1]["B"]),
                 "ordinary-source envelope differs from complete ternary layer")
            checks += 1
        if count > 1:
            prior = Fraction(rows[-2]["B"])
            lower_increment = Fraction(2**(count-1), 3**count)
            need(value-prior >= lower_increment, "held monotone drift failed")
            checks += 1
    # Two concrete proposed coercive bounds, not all conceivable drift rates.
    b12, b13 = (Fraction(rows[k-1]["B"]) for k in [12, 13])
    need(b13-b12 < Fraction(1,13), "harmonic unit drift witness failed")
    b26 = Fraction(rows[25]["B"])
    need(b26-b13 < 1, "doubling-horizon unit drift witness failed")
    checks += 2
    # Integer residual stabilization on source prefixes with budget 30.
    n, x, count, carry, prefix_count = 27, 27, 0, 0, 0
    stable = []
    for time in range(1, 39):
        bit = x % 2
        if bit:
            carry = 3*carry + 2**(time-1)
            count += 1
        x = (3*x+1)//2 if bit else x//2
        modulus = 3**count
        q = carry * pow(2, -time, modulus) % modulus if count else 0
        r = ((2**time)*q-carry)//modulus
        need(r == n % 2**time, "least binary source residue mismatch")
        if 2**time > n:
            need(r == n, "fixed source did not stabilize")
        stable.append(dict(t=time, o=count, q=q, r=r,
                           height=str(Fraction((2**time)*q, modulus))))
        checks += 1
    # Periodic all-order geodesic controls have growing physical height.
    periodic = []
    for j in range(1, 7):
        word = "110"*j
        length, count = len(word), 2*j
        q = (-5) % (3**count)
        height = Fraction((2**length)*q, 3**count)
        periodic.append(dict(j=j, q=q, height=str(height)))
        if j >= 2:
            need(height >= Fraction(2**length, 2), "periodic height lower bound fails")
        checks += 1
    # The minus map has a positive all-expanding periodic source.
    for j in range(1, 9):
        value, endpoint, time, _ = point_after_odds(5, 2*j, sign=-1)
        # Oth odd endpoint is 10; a final even step leaves normalized height invariant.
        need(value == 5*Fraction(8, 9)**j and endpoint == 10 and time == 3*j-1,
             "minus-cycle coefficient control failed")
        checks += 1
    # Multiplier-five countercycle does not violate a no-divergence-only criterion.
    five_cycle = [13,33,83,208,104,52,26]
    for index, x in enumerate(five_cycle):
        image = (5*x+1)//2 if x%2 else x//2
        need(image == five_cycle[(index+1)%len(five_cycle)], "five-cycle failed")
    need(Fraction(5**3, 2**7)<1, "positive five-cycle must be contracting")
    checks += 8
    result=dict(checks=checks, rows=rows, fixed_source=stable,
                harmonic_drift_failure=str(b13-b12),
                doubled_horizon_failure=str(b26-b13),
                periodic_controls=periodic,
                scope="Exact finite identities and two scoped failed drift inequalities only.")
    return result
