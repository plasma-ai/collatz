"""Finite certificates for the decoder, phase obstruction, and paired returns."""

from itertools import product

from .model import (
    actual_word, canonical_endpoint, check, exact_support, incoming_fiber_rank,
    odd_head_rank, physical_affine, physical_step, replay, shifted_affine,
    valuation,
)


def decoder(data):
    fibers_checked = 0
    for length in range(1, 9):
        fibers = {}
        for letters in product("EO", repeat=length):
            word = "".join(letters)
            odds, constant = shifted_affine(word)
            fiber = fibers.setdefault(constant, {})
            check(odds not in fiber, "one word per prescribed count and constant")
            fiber[odds] = word
        for constant, expected in fibers.items():
            check(exact_support(length, constant) == expected,
                  "decoder equals the complete small constant fiber")
            fibers_checked += 1
    check(fibers_checked == 262, "complete lengths one through eight")
    check(exact_support(0, 0) == {0: ""}, "empty word boundary")
    check(exact_support(0, 1) == {}, "empty word rejects wrong constant")
    fixture = data["constant_fiber"]
    expected = {int(k): v for k, v in fixture["words"].items()}
    check(exact_support(fixture["length"], fixture["constant"]) == expected,
          "complete retained length-28 constant fiber")
    return {"small_fibers": fibers_checked, "retained_support": sorted(expected)}


def phase(data):
    z = data["phase"]
    R, U = z["R"], z["U"]
    check(R == 2**z["i"]*z["w"] and U == 3**z["i"]*z["w"],
          "phase source reserve and unit")
    check(z["w"] % 2 == 1 and z["w"] % 3 != 0 and U % 128 == 11,
          "phase source complete arithmetic guard")
    check(canonical_endpoint(R) == U, "original phase endpoint")
    check(z["quarter_R"]*4 == R and z["quarter_U"]*9 == U,
          "fixed quarter source keeps original rank")
    check(canonical_endpoint(z["quarter_R"]) == z["quarter_U"],
          "quarter phase endpoint")
    word, states = actual_word(U-1, z["original_terminal_clock"])
    qword, qstates = actual_word(z["quarter_U"]-1, z["quarter_terminal_clock"])
    shifts, qshifts = [n+1 for n in states], [n+1 for n in qstates]
    check(word.startswith(z["seed"]) and shifts[:8] == z["seed_shifts"],
          "complete native seven-letter seed")
    check(qword.startswith("EOEOOEO"), "native quarter overlap seed")
    check(shifts[6] == 3*qshifts[6]-3, "six-letter residual relation")
    check(shifts[-1] == qshifts[-1] == z["terminal_shift"] == 3,
          "both finite terminal traces end at shifted three")
    check(all(a not in (2, 3) for a in shifts[:-1]) and
          all(a not in (2, 3) for a in qshifts[:-1]),
          "stated clocks are the first terminal-cycle entries")
    check((len(word)-len(qword)) % 2 == 1, "opposite terminal clock phases")
    check(replay(2, "EO") == [2, 1, 2], "literal shifted terminal cycle")
    ranks = [rank for a in shifts[:8] if (rank := incoming_fiber_rank(a)) is not None]
    check(ranks == z["seed_fiber_ranks"] and min(ranks) == R,
          "no smaller incoming-fiber source meeting through the seed")
    payments = [(clock, rank) for clock, a in enumerate(shifts)
                if (rank := incoming_fiber_rank(a)) is not None and rank < R]
    check(payments[0] == (z["direct_payment_clock"], z["direct_payment_rank"]),
          "first direct incoming-fiber payment")
    cut = z["lookahead_cut_clock"]
    rank, halves, head, reserve = odd_head_rank(states[cut])
    check((rank, cut+halves, head) ==
          (z["lookahead_rank"], z["lookahead_meeting_clock"], states[12]),
          "clock-six normalization meets only at clock twelve")
    check(cut+halves > len(z["seed"]), "lookahead does not meet by the seed clock")
    check(replay(rank-1, "O"*reserve)[-1] == states[12],
          "literal source824 meeting at the reported later clock")
    left, right, meeting = z["unequal_meeting"]
    check(shifts[left] == qshifts[right] == meeting, "unequal-clock quarter meeting")
    repair = z["changed_constant_repair"]
    small_U = canonical_endpoint(repair["Q"])
    alternative, alternative_states = actual_word(small_U-1, repair["clock"])
    check(alternative == "EO"*48 and alternative_states[-1] == states[-1],
          "changed-constant source2 literal meeting")
    o, B = shifted_affine(word)
    h, C = shifted_affine(alternative)
    check((B, C) == (repair["actual_B"], repair["alternative_B"]),
          "retained changed constants")
    check(3**o*U+B-C == 3**h*small_U and repair["Q"] < R,
          "full changed-constant numerator and original rank")
    return {"original_shift_trace": shifts, "quarter_shift_trace": qshifts,
            "incoming_seed_ranks": ranks, "first_direct_payment": payments[0],
            "lookahead": {"rank": rank, "cut": cut, "meeting_clock": cut+halves}}


def edits(data):
    fixture = data["constant_fiber"]
    z = data["overlap_calibration"]
    W, V = fixture["words"]["10"], fixture["words"]["12"]
    B = fixture["constant"]
    born = list(W)
    for position in z["birth_positions"]:
        check(born[position] == "E", "retained birth changes an even letter")
        before = shifted_affine("".join(born))[1]
        prefix = shifted_affine("".join(born[:position]))[1]
        suffix_odds = born[position+1:].count("O")
        born[position] = "O"
        check(shifted_affine("".join(born))[1]-before ==
              3**suffix_odds*(2*prefix-2**position), "retained odd-count birth debt")
    born = "".join(born)
    check(shifted_affine(born)[1]-B == z["birth_debt"], "retained combined birth debt")

    def signed_path(start, target):
        check(len(start) == len(target) and start.count("O") == target.count("O"),
              "signed path keeps length and count")
        current = list(start)
        moves = []
        for position in range(len(current)):
            if current[position] == target[position]:
                continue
            k = next(k for k in range(position+1, len(current)) if current[k] == target[position])
            while k > position:
                j = k-1
                before = "".join(current)
                direction = -1 if before[j:j+2] == "EO" else 1
                weight = 2**j*3**before[j+2:].count("O")
                current[j], current[j+1] = current[j+1], current[j]
                check(shifted_affine("".join(current))[1]-shifted_affine(before)[1] ==
                      direction*weight, "every signed adjacent swap has its exact weight")
                moves.append(direction*weight)
                k -= 1
        check("".join(current) == target, "signed path reaches its exact target")
        return moves

    birth_moves = signed_path(born, V)
    check(len(birth_moves) == z["birth_swaps"] and sum(birth_moves) == -z["birth_debt"],
          "signed swaps cancel the complete retained birth debt")
    current = "E"*16+"O"*12
    while shifted_affine(current)[1] != B:
        debt = shifted_affine(current)[1]-B
        choices = [(2**j*3**current[j+2:].count("O"), j) for j in range(27)
                   if current[j:j+2] == "EO" and 2**j*3**current[j+2:].count("O") <= debt]
        if not choices:
            break
        _, j = max(choices)
        current = current[:j]+"OE"+current[j+2:]
    check(current == z["greedy_final_word"] and
          shifted_affine(current)[1]-B == z["greedy_final_debt"] > 0,
          "greedy decreasing-debt rule stalls at its exact fixture")
    repair = signed_path(current, V)
    check(len(repair) == z["greedy_repair_swaps"] and
          sum(delta > 0 for delta in repair) == z["greedy_repair_increasing_swaps"],
          "retained signed repair uses increasing moves")
    U = canonical_endpoint(z["R"])
    quarter = canonical_endpoint(z["quarter_R"])
    check(4*z["quarter_R"] == z["R"] and 9*quarter == U,
          "overlap calibration retains full original rank")
    actual = replay(U-1, W)
    other = replay(quarter-1, V)
    check(actual[-1] == other[-1], "final repaired word is a native quarter-source meeting")
    ranks = [rank for n in actual if (rank := incoming_fiber_rank(n+1)) is not None]
    check(min(ranks) == z["R"], "native overlap payment predates direct incoming-rank descent")
    return {"birth_constant_changes": birth_moves, "greedy_repair_changes": repair,
            "native_original_rank": z["R"], "native_quarter_rank": z["quarter_R"]}


def returns(data):
    blocks = data["blocks"]
    check(len(blocks) == 2, "two retained paired blocks")
    N, a = 2**22, 3**14
    d = a-N
    check((N, a, d) == (4194304, 4782969, 588665), "exact shared block scale")
    for block in blocks:
        check(block["L"] == len(block["W"]) == len(block["V"]) == 22,
              "retained paired block lengths")
        check(physical_affine(block["V"]) == (14, block["B"]) and
              physical_affine(block["W"]) == (14, block["D"]),
              "retained physical affine constants")
        check(block["D"] == 3*block["B"]+d, "same-orientation return identity")
        check((-block["B"]*pow(a, -1, N)) % N == block["residue"],
              "exact driver native cylinder")
        check((3*block["residue"]-1) % N == (-block["D"]*pow(a, -1, N)) % N,
              "upper cylinder compatible with the driver")
        upper = replay(3*block["m"]-1, block["W"])
        driver = replay(block["m"], block["V"])
        check(driver[-1] == block["new_m"] and upper[-1] == 3*driver[-1]-1,
              "literal retained paired return")
        check(driver[-1] > block["m"], "native return expands the parameter")
        for length in range(1, 22):
            p, D = physical_affine(block["W"][:length])
            q, B = physical_affine(block["V"][:length])
            merger = p+1 == q and D-3**p == B
            same_return = p == q and D-3**p-3*B == -2**length
            check(not merger and not same_return, "no earlier symbolic merger or oriented return")
    source = data["unpaid_original"]
    i, w, R, U = (source[k] for k in ("i", "w", "R", "U"))
    check(R == 2**i*w and U == 3**i*w and w % 2 == 1 and w % 3 != 0,
          "unpaid source canonical integrality")
    check(w == ((64*blocks[0]["residue"]-31)*pow(3**(i+1), -1, 2**28)) % 2**28,
          "unpaid source native return guard")
    check(canonical_endpoint(R) == U and source["quarter_R"]*4 == R,
          "unpaid original and fixed quarter ranks")
    check(canonical_endpoint(source["quarter_R"]) == U//9,
          "unpaid quarter literal endpoint")
    actual = replay(U-1, "EOEEEO"+blocks[0]["W"])
    other = replay(U//9-1, "EOEOOE"+blocks[0]["V"])
    m = (3*U+31)//64
    check(U % 64 == 11 and m == source["m"] and
          m % N == blocks[0]["residue"], "unpaid overlapping native seed")
    check((actual[6], other[6]) == (3*m-1, m), "unpaid pair enters the first block")
    check(other[-1] == source["return_parameter"] > m and
          actual[-1] == 3*other[-1]-1, "unpaid source realizes expanding return")
    ranks = [odd_head_rank(n)[0] for n in actual]
    check(min(ranks) == source["minimum_normalized_rank"] > R,
          "every displayed odd-head normalization exceeds original rank")
    incoming = [rank for n in actual if (rank := incoming_fiber_rank(n+1)) is not None]
    check(incoming[0] == R and min(incoming) == R,
          "no smaller direct incoming-fiber rank in the displayed word")
    B1, B2 = (block["B"] for block in blocks)
    check(B2-B1 == 18432 and valuation(B2-B1, 2) == 11,
          "distinct centers differ by exactly eleven binary factors")
    repeat_orders = []
    for example in data["fixed_block_examples"]:
        count, initial = example["count"], example["initial"]
        driver, upper = initial, 3*initial-1
        orders = [valuation(d*driver+B1, 2)]
        for _ in range(count):
            next_driver = replay(driver, blocks[0]["V"])[-1]
            upper = replay(upper, blocks[0]["W"])[-1]
            check(N*(d*next_driver+B1) == a*(d*driver+B1),
                  "specific block affine-defect identity")
            driver = next_driver
            check(upper == 3*driver-1, "repeated native paired block")
            orders.append(valuation(d*driver+B1, 2))
        check(orders == list(range(22*count, -1, -22)), "exact finite repeated-block budget")
        repeat_orders.append(orders)
    switches = []
    for example in data["switch_examples"]:
        count, initial = example["count"], example["initial"]
        M = N**count
        target = (-B2*pow(d, -1, M)) % M
        residue = ((N*target-B1)*pow(a, -1, N*M)) % (N*M)
        check(initial > 0 and (initial-residue) % (N*M) == 0,
              "switch witness belongs to the constructed positive cylinder")
        driver = replay(initial, blocks[0]["V"])[-1]
        upper = replay(3*initial-1, blocks[0]["W"])[-1]
        check(upper == 3*driver-1, "first native switch block")
        orders = (valuation(d*initial+B1, 2), valuation(d*driver+B1, 2),
                  valuation(d*driver+B2, 2))
        check(orders == (33, 11, 22*count), "old budget33 to11 and new budget22r")
        for _ in range(count):
            previous = driver
            driver = replay(driver, blocks[1]["V"])[-1]
            upper = replay(upper, blocks[1]["W"])[-1]
            check(upper == 3*driver-1 and driver > previous,
                  "native second-block expansion")
        check(driver == example["final"] and valuation(d*driver+B2, 2) == 0,
              "exact second-block exit after the stated repetitions")
        switches.append({"r": count, "initial": initial, "orders": orders, "final": driver})
    return {"actual_physical_states": actual, "quarter_physical_states": other,
            "actual_normalized_ranks": ranks, "incoming_fiber_ranks": incoming,
            "repeat_orders": repeat_orders, "switches": switches}


def controls(_data):
    cycles = [(3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (5, 1, [13, 33, 83, 208, 104, 52, 26]),
              (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    for multiplier, offset, cycle in cycles:
        check([physical_step(n, multiplier, offset) for n in cycle] == cycle[1:]+cycle[:1],
              "complete nonterminal native control cycle")
        shifted = [n-1 if multiplier == 3 else 3*n+1 for n in cycle]
        sign = -1 if multiplier == 3 else 1
        for shift, n, following in zip(shifted, cycle, shifted[1:]+shifted[:1], strict=True):
            check((shift % 2 == 0) == (n % 2 == 1), "control binary shift guard")
            if multiplier == 5:
                check(shift >= 4 and shift % 3 == 1, "quinary positive native lattice")
            next_shift = (multiplier*shift if shift % 2 == 0 else shift+sign)//2
            check(next_shift == following, "control conjugacy has the native offset")
    pair_controls = [(3, -1, [3, 4, 2, 1], [1], [7, 10, 5]),
                     (5, 1, [3], [3, 8, 4, 2, 1], [13, 33, 83, 208, 104, 52, 26])]
    for multiplier, offset, initial, lower_cycle, upper_cycle in pair_controls:
        upper = multiplier*3+(offset-multiplier)//2
        check(upper == upper_cycle[0], "control paired relation from odd predecessor")
        check(all(physical_step(x, multiplier, offset) == y
                  for x, y in zip(initial, initial[1:])), "control driver reaches its cycle")
        for cycle in (lower_cycle, upper_cycle):
            check([physical_step(n, multiplier, offset) for n in cycle] == cycle[1:]+cycle[:1],
                  "control paired terminal cycle")
        check(set(lower_cycle).isdisjoint(upper_cycle), "control paired trajectories never intersect")
    algebra_checks = 0
    for multiplier, sign in ((3, 1), (3, -1), (5, 1)):
        for prefix, suffix in (("", ""), ("EOE", "OOEE"), ("OOEE", "EOEO")):
            j, s = len(prefix), suffix.count("O")
            before = shifted_affine(prefix+"EO"+suffix, multiplier, sign)[1]
            after = shifted_affine(prefix+"OE"+suffix, multiplier, sign)[1]
            check(after-before == -(multiplier-2)*sign*2**j*multiplier**s,
                  "native signed adjacent-swap identity")
            C = shifted_affine(prefix, multiplier, sign)[1]
            before = shifted_affine(prefix+"E"+suffix, multiplier, sign)[1]
            after = shifted_affine(prefix+"O"+suffix, multiplier, sign)[1]
            check(after-before == multiplier**s*((multiplier-1)*C-sign*2**j),
                  "native signed odd-count birth identity")
            algebra_checks += 2
    return {"nonterminal_cycles": len(cycles), "disjoint_pair_controls": 2,
            "signed_algebra_checks": algebra_checks}
