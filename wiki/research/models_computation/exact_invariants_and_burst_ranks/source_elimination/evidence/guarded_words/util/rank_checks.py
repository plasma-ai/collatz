"""Finite rank fixtures, complete smaller-source witnesses and ghost tests."""

from fractions import Fraction

from .model import (
    canonical, children, clear_minima, coordinates, endpoint, literal,
    literal_minimum, minimum, need, orbit_to_repeat, parent, parent_trace,
    replay, valuation,
)


def local_halves():
    count = 0
    for rank in range(4, 10000, 2):
        if rank % 3 == 0:
            continue
        exponent, unit = coordinates(rank)
        if exponent < 2 or 3**exponent*unit % 4 != 1:
            continue
        ancestor, cost, _ = parent(rank)
        half_ancestor, half_cost, _ = parent(rank//2)
        height = coordinates(ancestor)[0]
        first = "O"*exponent + "EE" + "O"*(height-1)
        second = "O"*(exponent-1) + "E" + "O"*height
        need(ancestor == half_ancestor and (cost, half_cost) == (2, 1),
             "local half-rank parents and budgets")
        need(first.count("O") == second.count("O"), "half words share odd count")
        need(literal(rank-1, first)[-1] == endpoint(ancestor),
             "larger half-merger literal word")
        need(literal(rank//2-1, second)[-1] == endpoint(ancestor),
             "smaller half-merger literal word")
        count += 1
    need(count == 832, "complete stated half-merger input range", count)
    return f"{count} guarded canonical ranks below 10000"


def twin_and_avoidance():
    cases = [(304, 2, 304), (608, 1, 160), (770, 3, 160)]
    for rank, budget, expected in cases:
        need(minimum(rank, budget) == expected, "twin full-grammar minimum")
        need(literal_minimum(endpoint(rank), budget) == expected,
             "twin independent raw inverse minimum")
    traces = []
    for source in range(2, 304, 2):
        if source % 3 == 0:
            continue
        trace = parent_trace(source)
        raw, cycle = orbit_to_repeat(source-1)
        need(304 not in trace, "smaller-source full parent trace avoids 304", source)
        need(endpoint(304) not in raw, "smaller-source raw orbit avoids Psi(304)",
             source)
        need(set(cycle) == {1, 2}, "smaller-source raw orbit closes on {1,2}")
        traces.append(trace)
    need(len(traces) == 101, "all 101 possible smaller canonical sources checked")
    need(max(len(trace)-1 for trace in traces) == 24,
         "maximum length of retained-range parent witnesses")
    for parameter in range(32):
        rank = 304+46656*parameter
        payer = 160+24576*parameter
        ancestor = 770+118098*parameter
        need(valuation(rank, 2) == 4 and valuation(4*rank-1, 3) == 5,
             "twin family exact guards")
        need(parent(rank)[:2] == (ancestor, 1), "original twin family parent")
        need(parent(2*rank)[:2] == (ancestor, 2), "larger twin family parent")
        need(parent(payer)[:2] == (2*rank, 1) and payer < rank,
             "larger twin's lower source")
        need(minimum(rank, 2) == rank and minimum(2*rank, 1) == payer,
             "twin family finite minima")
        height = coordinates(ancestor)[0]
        first = "OOOOE"+"O"*height
        second = "OOOOOEOOOOOEE"+"O"*(height-1)
        need(literal(rank-1, first)[-1] == literal(payer-1, second)[-1]
             == endpoint(ancestor), "twin family literal meeting")
    clear_minima()
    return "101 complete parent and raw-T avoidance traces; 32 twin-family inputs"


def noncanonical():
    labels = (("S", 1), ("S", 0), ("B", 5), ("B", 1), ("B", 7))
    expected = [11548, 69286, 277142, 72992, 97322, 11392]
    need(replay(11548, labels) == (expected, 7), "essential noncanonical witness")
    need([q for q, _, _ in children(11548)] == [46190, 69286],
         "all root siblings at the noncanonical fixture")
    for rank, budget, value in ((11548, 7, 11392), (46190, 5, 46190)):
        need(minimum(rank, budget) == value, "essential-sibling grammar minimum")
        need(literal_minimum(endpoint(rank), budget) == value,
             "essential-sibling independent literal minimum")
    for parameter in range(32):
        rank = 11548+12754584*parameter
        payer = 11392+12582912*parameter
        need(valuation(rank, 2) == 2 and valuation(4096*rank-2359, 3) == 12,
             "noncanonical family native guard")
        values, cost = replay(rank, labels)
        need(cost == 7 and values[-1] == payer < rank,
             "noncanonical family pays original")
        need(Fraction(524288*rank-301952, 531441) == payer,
             "noncanonical family affine formula")
    for reserve in range(13):
        unit = 57*pow(3**reserve, -1, 64) % 64
        while unit % 3 == 0:
            unit += 64
        rank = (3**reserve*unit+7)//16
        need(rank % 4 == 0 and rank % 3 != 0
             and valuation(16*rank-7, 3) == reserve,
             "three-edge complement exact valuation")
        values, cost = replay(rank, (("S", 1), ("S", 0), ("B", reserve+1)))
        payer = 2**(reserve+1)*unit
        need(values[-1] == payer and cost == 5, "three-edge complement decoder")
        need((payer < rank) == (reserve >= 9), "three-edge payment threshold")
    clear_minima()
    return "full 11548 sibling comparison, 32 family inputs, reserve complement 0..12"


def inverse_tree_and_spine():
    backbone, side_roots = [4], []
    for _ in range(12):
        rank = backbone[-1]
        branches = children(rank)
        selected = next(q for q, _, label in branches if label == ("S", 0))
        need(parent(selected)[0] == rank, "backbone edge decodes")
        others = [q for q, _, label in branches if label != ("S", 0)]
        if others:
            side_roots.append(others[0])
        else:
            need(len(children(selected)) >= 2, "isolated single-child vertex branches next")
        backbone.append(selected)
    need(len(set(backbone)) == len(backbone), "finite inverse-tree backbone is simple")
    need(len(set(side_roots)) == len(side_roots), "reserved side roots are distinct")
    need(not set(side_roots).intersection(backbone), "side roots leave this backbone")
    ancestors, costs = [128], [0]
    for _ in range(4):
        ancestor, cost, _ = parent(ancestors[-1])
        ancestors.append(ancestor)
        costs.append(costs[-1]+cost)
    need(ancestors == [128, 1094, 274, 206, 52]
         and costs == [0, 1, 3, 4, 6], "128 actual-ancestor and budget fixture")
    count, visits_last = 0, False
    for rank in range(2, 128, 2):
        if rank % 3 == 0:
            continue
        trace = parent_trace(rank)
        need(not set(trace).intersection(ancestors[:4]),
             "128 first four ancestors avoid every smaller source", rank)
        visits_last |= 52 in trace
        count += 1
    need(count == 42 and visits_last, "complete 128 smaller-source range and final payment")
    return "12 backbone edges; all 42 smaller canonical sources at 128"


def ghosts():
    total = literal_count = 0
    for budget in range(9):
        modulus = 3**(2*budget) if budget else 3
        ranks = {2+2*parameter*modulus for parameter in range(1, 33)}
        for exponent in range(1, 15):
            unit = 2*pow(2**exponent, -1, modulus) % modulus
            if unit % 2 == 0:
                unit += modulus
            ranks.add(2**exponent*unit)
        need(len(ranks) == 41, "positive-ghost deterministic range size")
        for rank in sorted(ranks):
            need(minimum(rank, budget) == rank, "positive-ghost finite minimum")
            if budget <= 5:
                need(literal_minimum(endpoint(rank), budget) == rank,
                     "positive-ghost raw inverse comparison")
                literal_count += 1
            total += 1
        clear_minima()
    need(total == 369 and literal_count == 246, "positive-ghost declared coverage")
    for budget in (1, 2, 4, 6):
        modulus = 3**(2*budget)
        for exponent in (1, 2, 17, 64):
            unit = 2*pow(2**exponent, -1, modulus) % modulus
            if unit % 2 == 0:
                unit += modulus
            unit += 2*modulus
            rank = 2**exponent*unit
            need(rank % modulus == 2 and coordinates(rank)[0] == exponent,
                 "long-reserve positive-ghost guard")
            need(minimum(rank, budget) == rank, "long-reserve positive-ghost minimum")
            clear_minima()
    ancestors_checked = ancestor_literals = 0
    for budget in range(1, 9):
        modulus = 3**(2*budget)
        for exponent in (3, 7, 11, 31, 63):
            unit = 2*pow(2**exponent, -1, modulus) % modulus
            unit += modulus*((1-unit)*pow(modulus, -1, 8) % 8)
            rank = 2**exponent*unit
            ancestor, cost, kind = parent(rank)
            need(rank % modulus == 2 and unit % 8 == 1
                 and cost == kind == 1 and coordinates(ancestor)[0] == 1,
                 "first-ancestor CRT guards")
            need(sorted((q, c) for q, c, _ in children(ancestor))
                 == [(rank, 1), (2*rank, 2)], "entire first-ancestor child list")
            need(ancestor > rank and minimum(rank, budget) == rank,
                 "first-ancestor original branch bound")
            need(minimum(2*rank, budget-1) > rank,
                 "fractional-ghost larger-twin strict bound")
            need(minimum(ancestor, budget+1) == rank,
                 "complete first-ancestor minimum")
            if budget <= 4:
                need(literal_minimum(endpoint(ancestor), budget+1) == rank,
                     "first-ancestor raw inverse comparison")
                ancestor_literals += 1
            ancestors_checked += 1
            clear_minima()
    need(ancestors_checked == 40 and ancestor_literals == 20,
         "first-ancestor declared coverage")
    for exponent in (1, 3, 7, 15, 31):
        rank = 2**exponent
        ancestor, _, _ = parent(rank)
        value = Fraction(3**(exponent+1)-1, 4)
        ghost = Fraction(-1, 4)
        need(value == endpoint(ancestor), "negative-ghost exact initial endpoint")
        value, ghost = (2*value-1)/3, (2*ghost-1)/3
        value, ghost = 2*value, 2*ghost
        need(value == 3**exponent-1 and ghost == -1,
             "negative-ghost first actual return")
        for _ in range(exponent):
            value, ghost = (2*value-1)/3, (2*ghost-1)/3
            need(value.denominator == 1 and value > 0,
                 "negative-ghost actual trajectory remains positive integral")
        need(value == rank-1 and ghost == -1, "negative-ghost long zero-cost tail")
    return ("369 positive-ghost cases (246 raw inverse), 16 long reserves, "
            "40 first ancestors (20 raw inverse), five negative ghosts")
