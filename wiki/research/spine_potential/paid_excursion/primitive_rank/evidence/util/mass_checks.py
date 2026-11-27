"""Exact first-passage bounds and conductor costs for the proposed repairs."""
from fractions import Fraction
from math import comb, log, log2
import json
from pathlib import Path

def inverse_first_passage(depth):
    alive = {0: 1}
    passage = Fraction(0)
    rows = []
    p3 = [3 ** j for j in range(depth + 1)]
    for k in range(1, depth + 1):
        new = {}
        for o, count in alive.items():
            for oo in (o, o + 1):
                if p3[oo] > 2 ** k:
                    passage += Fraction(count, p3[oo])
                else:
                    new[oo] = new.get(oo, 0) + count
        alive = new
        tail = sum((Fraction(count * p3[o], 4 ** k) for o, count in alive.items()), Fraction(0))
        if k in (1, 2, 4, 8, 16, 32, 64, 128, 256):
            rows.append({'k': k, 'cylinder_sum_lower': str(passage), 'upper': str(passage + tail), 'lower_float': float(passage), 'upper_float': float(passage + tail)})
    if not rows[0]['upper'] == '7/12':
        raise AssertionError("rows[0]['upper'] == '7/12'")
    if not passage + tail < Fraction(2, 3):
        raise AssertionError('passage + tail < Fraction(2, 3)')
    return rows

def backwards_density(q, A=3, M=2):
    allowed = [o for o in range(q + 1) if M * A ** o >= 2 ** q and A ** o <= M * 2 ** q]
    rho = sum((Fraction(comb(q, o), A ** o) for o in allowed), Fraction(0))
    return {'q': q, 'A': A, 'o': allowed, 'union_density': str(rho), 'rate_per_bit': -log2(float(rho)) / q if rho else None}

def crt_costs(q, ell, X, M=2):
    counts_future = sum((comb(ell, o) for o in range(ell + 1) if M * 3 ** o >= 2 ** ell))
    upper = Fraction(0)
    classes = 0
    for o in range(q + 1):
        if M * 3 ** o >= 2 ** q and 3 ** o <= M * 2 ** q:
            pair_count = comb(q, o) * counts_future
            modulus = 2 ** ell * 3 ** o
            upper += pair_count * (Fraction(X, modulus) + 1)
            classes += pair_count
    return {'past': q, 'future': ell, 'X': X, 'upper': str(upper), 'log2_upper': log2(float(upper)), 'boundary_classes': classes}

def audit_scan():
    cap = 4000
    for u in range(1, cap + 1):
        o = int(__import__('math').ceil(u * log(2) / log(3) - 1e-12))
        if not 3 ** (o - 1) < 2 ** u < 3 ** o:
            raise AssertionError('3 ** (o - 1) < 2 ** u < 3 ** o')
    return {'certified_omin_entries': cap}

def run():
    return {'inverse_first_passage': inverse_first_passage(256), 'backwards_density': [backwards_density(q, A) for A in (3, 5) for q in (16, 32, 64, 128, 256)], 'crt_costs': [crt_costs(q, 64 - q, 2 ** 64) for q in (0, 8, 16, 24, 32, 40, 48, 56, 64)], 'scan_audit': audit_scan()}
