"""Deterministic complete-manifest faults for the producer's author check.

The two primitive exceptions live in test_controls.py. No production command
accepts substituted constants, a forcing waiver, or alternate slice bounds.
"""

from copy import deepcopy

from .arithmetic import (
    budget_passes, first_member, last_member, occupancy, orbit_object,
    recompute, require, sort_objects, update_totals,
)


TARGETS = {
    'overlapping_clipped_supports': 6,
    'occupancy_off_by_one': 5,
    'underforced_prefix': 3,
    'budget_depth_3001': 4,
    'raised_pinch_cutoff': 8,
    'budget_largest_endpoint': 4,
    'residual_modulus_coarsened': 6,
}


def refresh_occupancy(obj):
    obj['occupancy'] = str(occupancy(int(obj['a']), obj['m'],
                                      int(obj['lower_exclusive']), int(obj['upper_inclusive'])))


def fixtures(context, good):
    require(good['slice']['h'] == 50 and good['conclusion']['unconditional_exclusion'],
            'controls require the complete h = 50 producer manifest')
    result = {'valid': deepcopy(good)}
    broad = next(i for i, obj in enumerate(good['budget']) if int(obj['occupancy']) >= 2)
    original = good['budget'][broad]
    a, m = int(original['a']), original['m']
    lower = int(original['lower_exclusive'])
    first = first_member(a, m, lower)

    fault = deepcopy(good)
    left, right = deepcopy(original), deepcopy(original)
    left['upper_inclusive'] = str(first)
    right['lower_exclusive'] = str(first - 1)
    refresh_occupancy(left)
    refresh_occupancy(right)
    fault['budget'][broad:broad + 1] = [left, right]
    sort_objects(fault)
    result['overlapping_clipped_supports'] = fault

    valid_split = deepcopy(good)
    right = deepcopy(right)
    right['lower_exclusive'] = str(first)
    refresh_occupancy(right)
    valid_split['budget'][broad:broad + 1] = [left, right]
    sort_objects(valid_split)
    update_totals(valid_split)
    result['valid_clipped_split'] = valid_split

    fault = deepcopy(good)
    fault['budget'][0]['occupancy'] = str(int(fault['budget'][0]['occupancy']) + 1)
    result['occupancy_off_by_one'] = fault

    fault = deepcopy(good)
    for index, obj in enumerate(fault['budget']):
        cumulative = sum(obj['word'])
        if obj['m'] != cumulative + 1:
            continue
        mutated = deepcopy(obj)
        mutated['m'] = cumulative
        mutated['a'] = str(int(obj['a']) % (1 << cumulative))
        # Isolate the missing forcing bit: the canonical representative must
        # still have the stated word, so m equals the recomputed c_n too.
        data = recompute(int(mutated['a']), len(mutated['word']))
        if data.word != tuple(mutated['word']) or data.c != mutated['m']:
            continue
        refresh_occupancy(mutated)
        if int(mutated['occupancy']) < 2:
            continue
        first = first_member(int(mutated['a']), mutated['m'], int(mutated['lower_exclusive']))
        second = first + (1 << mutated['m'])
        if (recompute(first, len(data.word)).word != data.word
                or recompute(second, len(data.word)).word == data.word):
            continue
        key = (mutated['a'], mutated['m'], mutated['lower_exclusive'], mutated['upper_inclusive'])
        if any((other['a'], other['m'], other['lower_exclusive'], other['upper_inclusive']) == key
               for j, other in enumerate(fault['budget']) if j != index):
            continue
        fault['budget'][index] = mutated
        break
    else:
        raise ValueError('no exact one-bit underforcing fixture with differing supported words')
    sort_objects(fault)
    result['underforced_prefix'] = fault

    fault = deepcopy(good)
    index = next(i for i, obj in enumerate(fault['budget']) if int(obj['occupancy']) == 1)
    obj = fault['budget'][index]
    lower, upper = int(obj['lower_exclusive']), int(obj['upper_inclusive'])
    x = first_member(int(obj['a']), obj['m'], lower)
    data = recompute(x, 3001)
    m = max(obj['m'], data.c + 1)
    fault['budget'][index] = orbit_object(x % (1 << m), m, data.word, lower, upper, 'budget')
    sort_objects(fault)
    result['budget_depth_3001'] = fault

    # Raise one cutoff past its first candidate, removing exactly that member
    # from the orbit family so stages 5--7 remain valid. Stage 8 must decide it.
    fault = deepcopy(good)
    candidates = []
    for index, obj in enumerate(fault['budget']):
        candidates.append((first_member(int(obj['a']), obj['m'], int(obj['lower_exclusive'])), index))
    x, index = min(candidates)
    z = (x + 1 & -(x + 1)).bit_length() - 1
    pinch = next(obj for obj in fault['pinch'] if obj['z'] == z)
    pinch['cutoff'] = str(x + 1)
    pinch['occupancy'] = str(occupancy((1 << z) - 1, z + 1, context.F, x))
    obj = fault['budget'][index]
    obj['lower_exclusive'] = str(x)
    refresh_occupancy(obj)
    if int(obj['occupancy']) == 0:
        del fault['budget'][index]
    sort_objects(fault)
    update_totals(fault)
    result['raised_pinch_cutoff'] = fault

    # A real production endpoint fault: the smaller parent member passes
    # BUDGET while the larger member fails. Coarsening still forces the word.
    for index, obj in enumerate(good['budget']):
        if int(obj['occupancy']) != 1 or obj['m'] <= sum(obj['word']) + 1:
            continue
        m = obj['m'] - 1
        a = int(obj['a']) % (1 << m)
        lower, upper = int(obj['lower_exclusive']), int(obj['upper_inclusive'])
        data = recompute(a, len(obj['word']))
        if data.word != tuple(obj['word']):
            continue
        xmin, xmax = first_member(a, m, lower), last_member(a, m, upper)
        if (budget_passes(xmin, len(data.word), data.c, data.W, data.power3, context.T220)
                and not budget_passes(xmax, len(data.word), data.c, data.W, data.power3, context.T220)):
            fault = deepcopy(good)
            fault['budget'][index] = orbit_object(a, m, data.word, lower, upper, 'budget')
            sort_objects(fault)
            result['budget_largest_endpoint'] = fault
            break
    require('budget_largest_endpoint' in result, 'no discriminating BUDGET endpoint fixture')

    # Coarsening a partial leaf can overlap a sibling. Give it no certificate
    # so the enlarged endpoint cannot cause a prior check-4 rejection.
    for index, obj in enumerate(good['budget']):
        if int(obj['occupancy']) != 1 or obj['m'] <= sum(obj['word']) + 1:
            continue
        m = sum(obj['word']) + 1
        a = int(obj['a']) % (1 << m)
        lower, upper = int(obj['lower_exclusive']), int(obj['upper_inclusive'])
        data = recompute(a, len(obj['word']))
        if occupancy(a, m, lower, upper) > 1 and data.word == tuple(obj['word']):
            fault = deepcopy(good)
            del fault['budget'][index]
            fault['residual'].append(orbit_object(a, m, data.word, lower, upper, 'residual'))
            sort_objects(fault)
            result['residual_modulus_coarsened'] = fault
            break
    require('residual_modulus_coarsened' in result, 'no residual overlap regression fixture')
    return result
