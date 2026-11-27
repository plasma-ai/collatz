"""Exact equal-clock endpoint-cone witnesses, clock obstruction and controls."""

import itertools
import json
from pathlib import Path

from .model import (
    affine, canonical, coordinates, endpoint, fiber, literal, need,
    orbit_to_repeat, path_to_two, valuation,
)
from .word_checks import LONG_V, LONG_W


def endpoint_cone():
    asset = Path(__file__).resolve().parents[1] / "assets" / "endpoint_meetings.json"
    witnesses = json.loads(asset.read_text())
    originals = [14, 20, 28, 44, 76, 112, 124, 128, 160, 200, 232, 304, 11548]
    need([row["original"] for row in witnesses] == originals,
         "endpoint witness asset covers the exact declared sources")
    changed_units = set()
    for row in witnesses:
        rank, payer = row["original"], row["payer"]
        first, second = row["source_word"], row["payer_word"]
        exponent, unit = coordinates(rank)
        other_exponent, other_unit = coordinates(payer)
        need(0 < payer < rank and len(first) == len(second),
             "smaller equal-clock endpoint source")
        odd, constant = affine(first)
        other_odd, other_constant = affine(second)
        numerator = 3**(exponent+odd)*unit+constant-other_constant
        need(numerator > 0 and numerator % 2 == 1,
             "endpoint-cone numerator is positive odd")
        reserve = valuation(numerator, 3)
        need(reserve > other_odd and reserve-other_odd == other_exponent,
             "endpoint-cone exact ternary reserve")
        other_shift = numerator//3**other_odd
        need(other_shift == endpoint(payer)+1 and canonical(other_shift) == payer,
             "endpoint-cone canonical decoder")
        need(literal(endpoint(rank), first)[-1]
             == literal(endpoint(payer), second)[-1] == row["common_endpoint"],
             "retained endpoint meeting is a native literal equality")
        need((len(path_to_two(endpoint(rank)))-1) % 2
             == (len(path_to_two(endpoint(payer)))-1) % 2,
             "meeting endpoints have the same terminal clock phase")
        if unit != other_unit:
            changed_units.add(rank)
        if rank == 200:
            need((odd, other_odd, constant, other_constant, other_shift)
                 == (7, 8, 22911, 62277, 219), "200 exact change-of-unit data")
        if rank == 11548:
            need((odd, other_odd, constant, other_constant, other_shift)
                 == (15, 16, 834504171, 1609345149, 3*(unit-6)),
                 "11548 exact change-of-unit data")
    need({200, 11548}.issubset(changed_units), "both specified changed-unit witnesses retained")

    expected_paths = {2: [2], 4: [8, 4, 2], 8: [26, 13, 20, 10, 5, 8, 4, 2]}
    for rank, expected in expected_paths.items():
        need(path_to_two(endpoint(rank)) == expected, "exact endpoint-phase anchor", rank)
    need((len(path_to_two(endpoint(44)))-1) % 2 == 1
         and (len(path_to_two(endpoint(22)))-1) % 2 == 0
         and (len(path_to_two(10))-1) % 2 == 0,
         "44 pure-half and even-head options have the opposite clock phase")
    return "13 retained literal meetings; two changed-unit decoders; exact 2/4/8 and 44 phase witnesses"


def finite_clock():
    candidate_count, word_count = 0, 0
    for horizon in range(1, 11):
        exponent = horizon+3
        modulus = 2**(horizon+1)
        unit = -pow(3**exponent, -1, modulus) % modulus
        while unit % 3 == 0:
            unit += modulus
        rank, shifted = 2**exponent*unit, 3**exponent*unit
        need(shifted % modulus == modulus-1 and unit % 2 == 1 and unit % 3,
             "finite-clock fixture satisfies all binary native guards")
        for length in range(1, horizon+1):
            first = "E"+"O"*(length-1)
            original_end = literal(endpoint(rank), first)[-1]
            odd, constant = affine(first)
            need((odd, constant) == (length-1, 3**(length-1)),
                 "early endpoint word has maximal zero-input constant")
            expected = [0] if length == 1 else [length-2, length-1]
            need(sorted(fiber(constant, length)) == expected,
                 "exact maximal-constant word options")
            for letters in itertools.product("EO", repeat=length):
                second = "".join(letters)
                other_odd, other_constant = affine(second)
                need(0 <= other_constant <= constant,
                     "all finite-clock competing constants lie in exact bound")
                word_count += 1
                numerator = 3**odd*shifted+constant-other_constant
                if numerator <= 0 or numerator % 2 == 0:
                    continue
                reserve = valuation(numerator, 3)
                if reserve <= other_odd:
                    continue
                other_shift = numerator//3**other_odd
                payer = canonical(other_shift)
                need(payer >= rank, "every native early endpoint candidate fails strict payment")
                need(literal(other_shift-1, second)[-1] == original_end,
                     "finite-clock cone candidate has all literal parity guards")
                candidate_count += 1
    need(word_count == sum(sum(2**length for length in range(1, horizon+1))
                           for horizon in range(1, 11)),
         "complete finite-clock alternate-word coverage")
    need(candidate_count > 0, "finite-clock candidate checks are nonvacuous")
    return (f"all {word_count} alternate words at every prefix of horizons 1..10; "
            f"{candidate_count} native endpoint candidates")


def native_controls():
    cases = (
        (3, -1, 5, [5, 7, 10]),
        (3, -1, 17, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
        (5, 1, 13, [13, 33, 83, 208, 104, 52, 26]),
        (5, 1, 17, [17, 43, 108, 54, 27, 68, 34]),
    )
    for multiplier, sign, initial, expected in cases:
        values, cycle = orbit_to_repeat(initial, multiplier, sign)
        need(values == cycle == expected and 1 not in cycle,
             "native nontrivial control cycle", (multiplier, sign, initial))
    need([affine(word, 5)[1] for word in (LONG_W, LONG_V)]
         == [957144645, 2512172517], "long plus-three collision is not a five-multiplier collision")
    return "3x-1 cycles through 5,17; 5x+1 cycles through 13,17; exact multiplier-five constants"
