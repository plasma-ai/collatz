"""Declared finite domains for the structured excursion arguments."""

import adaptive_horizon
import burst_clock
import burst_coefficients
import burst_packing
import endpoint_carry
import periodic_payment
import simple_payment
from burst_native import check


def horizons(spec, quick):
    out = adaptive_horizon.horizon_and_blocks()
    rational = adaptive_horizon.rational_horizon_and_bank()
    check(rational['rational_cycle']['horizon'] == 2965, 'rational horizon')
    check(rational['one_bank_fixture_count'] == 30, 'original-bank fixtures')
    return f"6000 thresholds, 220 certified CF terms, 74256 words, rational 3631-cycle and 30 whole-orbit banks; {out['threshold_records']}"


def simple(spec, quick):
    out = simple_payment.single_rise()
    return f"{out['unimodal_sources']} sources, {out['native_prefixes']} steps and native carry/control counterexamples"


def periodic(spec, quick):
    periodic_payment.close_drop_certificate()
    out = periodic_payment.native_families()['counts']
    check(out['sources'] == 1280 and out['steps'] == 180066, 'periodic family coverage')
    return f"infinite-k certificate, three nonintegral residuals and {out}"


def burst_examples(spec, quick):
    two = burst_coefficients.native_first_tests()['counts']
    check(two['sources'] == 1296 and two['steps'] == 88968, 'two-run coverage')
    five = burst_packing.five_run_first_tests()
    check(five['sources'] == 240 and five['steps'] == 47752, 'five-run coverage')
    failures = burst_coefficients.explicit_tests()
    return f"two-run {two}; five-run {five}; failures {failures}"


def packing(spec, quick):
    constants = burst_packing.packing_certificate()
    native = burst_packing.actual_prefix_packing()
    check(native['sources'] == 131071 and native['bursts'] == 52604, 'packing coverage')
    return f"{constants}; {native}"


def five_run(spec, quick):
    burst_packing.packing_certificate()
    cert = burst_packing.bounded_runs()
    expected = [913387962284,1888705265,601607]
    check([r['source_upper'] for r in cert['rows']] == expected, 'coefficient certificate rows')
    native = endpoint_carry.scan(2**20)
    return f"infinite parameter cutoff and exact coefficient bounds {expected}; native WC sources {native['count']}"


def weighted_carry(spec, quick):
    out = endpoint_carry.scan(2**20 if quick else 2**24)
    test = endpoint_carry.alternating_tail(2000)
    check(not test['native_first_descents'], 'unrecorded two-unit periodic descent')
    return f"cutoff {out['cutoff']}, {out['count']} sources, largest E/d {out['max_carry_ratio']}, close descents {len(out['close'])}; periodic k<=2000"


def general_clock(spec, quick):
    out = burst_clock.clock_and_overlap(20 if quick else 26)
    clock = out['general_body_clock']
    check(clock['max_body_time'] == ((35,590491) if quick else (51,45657327)), 'clock range witness')
    check(clock['fixture_count'] == 30, 'clock fixture coverage')
    return f"{clock['sources']} originals, cutoff {clock['cutoff']}, maximum body {clock['max_body_time']}; overlap {out['overlap']}; controls {out['bounded_carry_controls']}"
