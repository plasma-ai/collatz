"""Exact source-height and complete-root identities on the declared words."""
import math
from fractions import Fraction
from common import ex, leaves, node, records, require
def stripped(n, d):
    """Largest divisor of n supported on primes not dividing d."""
    while (g := math.gcd(n, d)) > 1:
        n //= g
    return n

def audit_path(ts, steps):
    current = ts[0]
    used = {0}
    binary_excess = 0
    product_h = product_q = product_packets = 1
    phase_drop = 0
    active_growth = Fraction(1)
    inactive_growth = Fraction(1)
    inactive_drop = 0
    omega = 0
    for r in steps:
        packet_indices = set(r['added_indices'])
        require(set(r['source_indices']) == used and packet_indices
                and not used.intersection(packet_indices)
                and packet_indices <= set(range(len(ts))), 'each original leaf used exactly once')
        a = sum(ts[i] for i in r["source_indices"])
        b = sum(ts[i] for i in r["added_indices"])
        require(a == current, "unchanged source path")
        z = node(a, b)
        binary_excess += z['kappa']
        require(z['phi'] * z['q'] == 2**z['kappa'], 'exact binary node functional')
        drop = max(ex.v(a, 3) - ex.v(b, 3), 0)
        growth = Fraction(a + b, a)
        if z["kappa"]:
            bp = ex.out(b // z["g"])
            require(Fraction(z["h"] * bp, z["q"] * 3 ** drop) == growth,
                    "exact active height identity")
            product_h *= z["h"]
            product_q *= z["q"]
            product_packets *= bp
            phase_drop += drop
            active_growth *= growth
            omega += max(ex.v(b, 3) - ex.v(a, 3), 0)
        else:
            inactive_growth *= growth
            inactive_drop += drop
        current += b
        used |= packet_indices
    require(current == sum(ts), "complete packet path")
    require(used == set(range(len(ts))), 'all original leaves retained')
    require(binary_excess == ex.v(sum(ts), 2) - ex.v(ts[0], 2), 'complete binary clock paid')
    require(phase_drop + inactive_drop == ex.v(ts[0], 3), "phase spent once")
    require(active_growth * inactive_growth == Fraction(sum(ts), ts[0]), "growth telescope")
    require(Fraction(product_h * product_packets, product_q * 3 ** phase_drop)
            == active_growth, "exact full price identity")
    bound = Fraction(product_q * 3 ** ex.v(ts[0], 3) * sum(ts), ts[0])
    require(product_h <= bound, "all-tree paid height bound")
    require(3 ** omega <= product_q * Fraction(sum(ts), ts[0]), "phase reuse bound")
    return dict(height_bits=ex.lg(product_h), outside_bits=ex.lg(product_q),
                automatic_bound_bits=ex.lg(bound.numerator)-ex.lg(bound.denominator),
                reused_phase=omega, source_growth_bits=ex.lg(sum(ts))-ex.lg(ts[0]),
                charged_packet_outside_bits=ex.lg(product_packets))

def finite_audit(ts):
    n = len(ts)
    full = (1 << n) - 1
    sums = [0] * (full + 1)
    for m in range(1, full + 1):
        bit = m & -m
        sums[m] = sums[m ^ bit] + ts[bit.bit_length() - 1]
    raw = math.prod(ex.out(t) for t in ts)
    count = 0
    local_escape = None
    creation = None
    # Every single source-path merge; enough to prove the tested identities
    # for every complete path without enumerating ordered set partitions.
    for mask in range(1, full, 2):
        a = sums[mask]
        remaining = full ^ mask
        packet = remaining
        while packet:
            b = sums[packet]
            z = node(a, b)
            if z["kappa"]:
                count += 1
                ap, bp = a // z["g"], b // z["g"]
                drop = max(ex.v(a, 3)-ex.v(b, 3), 0)
                require(Fraction(z["h"] * ex.out(bp), z["q"] * 3 ** drop)
                        == Fraction(a + b, a), "all-packet active identity")
                go = ex.out(z["g"])
                if local_escape is None and sums[full] % go:
                    local_escape = dict(source_mask=mask, packet_mask=packet,
                                        source=str(a), packet=str(b), outside_gcd=str(go),
                                        final_sum=str(sums[full]), kappa=z["kappa"])
                # Did a single preceding inactive addition create usable
                # content outside ALL original leaf coefficients?
                if creation is None and go > 1:
                    previous = (mask ^ 1)
                    while previous:
                        earlier = mask ^ previous
                        aa = sums[earlier]
                        zz = node(aa, sums[previous])
                        fresh = stripped(go, raw * aa)
                        if zz["kappa"] == 0 and fresh > 1:
                            creation = dict(before_mask=earlier, inactive_packet_mask=previous,
                                            active_packet_mask=packet, before=str(aa),
                                            inactive_packet=str(sums[previous]), active_packet=str(b),
                                            new_source=str(a), outside_gcd=str(go), fresh_factor=str(fresh),
                                            active_Q=str(z["q"]), active_kappa=z["kappa"],
                                            backfill=max(ex.v(b, 3)-ex.v(a, 3), 0))
                            break
                        previous = (previous-1) & (mask ^ 1)
            packet = (packet-1) & remaining
    return dict(active_transitions=count, local_gcd_not_in_final_bank=local_escape,
                fresh_inactive_content_consumed=creation)
def step(ts, current, packet):
    a = sum(ts[i] for i in current)
    b = sum(ts[i] for i in packet)
    z = node(a, b)
    return dict(source_indices=sorted(current), added_indices=sorted(packet), kappa=z["kappa"],
                H=str(z["h"]), Q=str(z["q"]), logH=ex.lg(z["h"]), logQ=ex.lg(z["q"]),
                source_v3=ex.v(a, 3), packet_v3=ex.v(b, 3))

def lift(ts, root_source):
    total = set(range(len(ts)))
    missing = min(total-root_source)
    p = missing-1
    steps = []
    current = {0}
    # Exact one-active-node construction of the original prefix p.
    if p >= 2:
        packet = set(range(2, p+1))
        steps.append(step(ts, current, packet))
        current |= packet
    if p:
        steps.append(step(ts, current, {1}))
        current.add(1)
    future = root_source-current
    if future:
        r = step(ts, current, future)
        require(r["kappa"] == 0, "future preload inactive")
        steps.append(r)
        current |= future
    steps.append(step(ts, current, total-current))
    require(sum(r["kappa"] > 0 for r in steps) <= 2, "at most two active nodes")
    cost = math.prod(int(r["Q"]) for r in steps if r["kappa"])
    return cost, steps
