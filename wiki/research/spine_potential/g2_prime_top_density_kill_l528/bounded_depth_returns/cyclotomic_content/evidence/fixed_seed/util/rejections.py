"""Consumer failure cases, run against the actual witness interface."""

from copy import deepcopy

from .build import history
from .lift_replay import check_modular
from .replay import check_history, check_parameters


def check_rejections(checker, assets):
    candidates = assets['census.json']['candidates']
    fixture = assets['fixtures.json'][0]

    def rejected(label, operation):
        try:
            operation()
        except (ValueError, KeyError, IndexError, TypeError, ZeroDivisionError):
            checker.check(label, True)
        else:
            checker.check(label, False, 'invalid consumer input was accepted')

    def mutation(label, change, source=fixture):
        h = deepcopy(source)
        change(h)
        rejected(label, lambda: check_history(h, candidates))

    mutation('reject wrong primitive pair',
             lambda h: h['occurrences'][0]['primitive'].__setitem__(0, 1))
    mutation('reject wrong signed evaluation',
             lambda h: h['occurrences'][0].__setitem__('evaluation', -h['occurrences'][0]['evaluation']))
    mutation('reject discarded post-pullback gcd',
             lambda h: h['occurrences'][0].__setitem__('gcd', 1))
    mutation('reject guaranteed precision substituted for exact precision',
             lambda h: h['occurrences'][0].__setitem__('precision', h['occurrences'][0]['precision_guaranteed']))
    mutation('reject a second height division',
             lambda h: h['occurrences'][0].__setitem__('height', h['occurrences'][0]['height'] // h['occurrences'][0]['gcd']))
    mutation('reject transplanted word',
             lambda h: h['occurrences'][0].__setitem__('start', 0))
    mutation('reject omitted occurrence', lambda h: h['occurrences'].pop())
    mutation('reject incomplete preceding prefix', lambda h: h['states'][2].__setitem__('E', 0))
    mutation('reject exit endpoint attached to accepted prefix',
             lambda h: h['states'][-1].__setitem__('z', h['exit']['z']))
    mutation('reject deleted switch', lambda h: h['switches'].pop())
    mutation('reject lost switch sign',
             lambda h: h['switches'][0]['delta_seed'].__setitem__(0, -h['switches'][0]['delta_seed'][0]))
    mutation('reject vanished real terminal term', lambda h: h['states'][-1].__setitem__('terminal', [0, 1]))
    family_switch = next(h for h in assets['histories.json'] if h['switches'])
    mutation('reject deleted switch into final D boundary', lambda h: h['switches'].clear(), family_switch)
    five = assets['fixtures.json'][-1]
    mutation('reject base-three shift on base-five input', lambda h: h.__setitem__('x0', h['z0'] - 1), five)
    anchor = next(h for h in assets['control_minus.json'] if h['z0'] == 4)
    mutation('reject zero as a successful certificate',
             lambda h: h['probes'][0].update(status='nonzero', precision=0, ratio=[1, 1]), anchor)
    partial = history(fixture['z0'], 3, 1, candidates, cap=1)
    checker.check('generator preserves cap exhaustion', partial['status'] == 'cap' and len(partial['word']) == 1)
    check_history(partial, candidates, complete=False)
    checker.check('partial trace is checkable at its stated scope', True)
    rejected('reject cap exhaustion as complete coverage', lambda: check_history(partial, candidates))
    rejected('reject inadmissible positive seed', lambda: history(5, 3, 1, candidates))
    rejected('reject negative block cap', lambda: history(4, 3, 1, candidates, cap=-1))
    rejected('reject omitted parameter', lambda: check_parameters(assets['parameters.json'][:-1]))

    def modular_mutation(label, change):
        row = deepcopy(assets['lifts.json']['rows'][-1])
        change(row)
        rejected(label, lambda: check_modular(row))

    modular_mutation('reject wrong lifted parameter', lambda r: r.__setitem__('a', r['a'] + 10))
    modular_mutation('reject wrong lifted seed residue',
                     lambda r: r.__setitem__('seed_residue', r['seed_residue'] + 2**r['cylinder_bits']))
    modular_mutation('reject lost modular prefix precision',
                     lambda r: r['states'][1].__setitem__('bits', r['evaluation_bits']))
    modular_mutation('reject modular residue passed as full evaluation',
                     lambda r: r['pullback'].__setitem__('evaluation', r['pullback']['evaluation_residue']))
    modular_mutation('reject modular fixture relabelled as full integer',
                     lambda r: r.__setitem__('scope', 'full_integer'))
    modular_mutation('reject discarded lifted switch sign',
                     lambda r: r['switches'][0]['delta'].__setitem__(0, -r['switches'][0]['delta'][0]))
    modular_mutation('reject discarded lifted terminal offset',
                     lambda r: r['states'][-1].__setitem__('terminal_offset', [0, 1]))
