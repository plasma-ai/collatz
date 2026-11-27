"""Complete bounded-depth decisions at unchanged packet exit meetings.

All intermediate bounds come from rho(Qx)<3^ceil(log2 R) for rho(x)<R.
No unbounded inverse depth or later meeting is excluded.
"""
from .common import OUTPUT, record_check

from pathlib import Path
import json
import time

from . import parents as parent

ROOT = OUTPUT
CHECKS = 0


def check(ok, why):
    global CHECKS
    CHECKS += 1
    record_check(ok, locals().get('why', locals().get('reason', locals().get('context', 'exact predicate'))))
    if not ok:
        raise AssertionError(why)


def decide(target, bound):
    low = parent.Parents(bound)
    one = low.find(target)
    if one:
        p, leg = one
        check(parent.rho(p)<bound and parent.q(p)==target, 'literal direct parent')
        return {'depth':1,'p':parent.rho(p)-1,'legs':[leg],
                'rank':parent.rho(p),'intermediate_count':0}
    middle = parent.Parents(low.cap)
    count = 0
    for z,second in middle.all(target):
        count += 1
        got = low.find(z)
        if got:
            p,first = got
            check(parent.rho(p)<bound and parent.q(p)==z and parent.q(z)==target,
                  'literal two-parent merger')
            return {'depth':2,'p':parent.rho(p)-1,'legs':[first,second],
                    'rank':parent.rho(p),'intermediate_count':count}
    return {'depth':None,'intermediate_count':count,
            'original_padding_cap':low.max_a,'intermediate_padding_cap':middle.max_a,
            'fiber_roots_tested':low.roots_seen}


def main():
    started = time.monotonic()
    old = json.loads((ROOT/'exit_recursion.json').read_text())
    cases = old['fixed_complement_sources']+[old['stationary_length_witness']]
    rows = []
    for row in cases:
        n,Z = row['n'],row['Z']
        x = parent.pi(n)
        target = x
        clock = row['ell']+row['r']+1
        for _ in range(clock):
            target = parent.q(target)
        check(target == parent.pi(Z),'original complete-burst clock')
        for name,z,offset in (('forced_exit',Z,0),
                              ('first_unforced',row['first_burst']['actual_endpoint'],1)):
            target = parent.pi(z)
            if offset:
                check(target==parent.q(parent.pi(Z)),'actual first unforced target')
            R = n+1
            no_increase = decide(target,R)
            paying = (no_increase if no_increase['depth'] is None else
                      decide(target,8*R//9+1))
            rows.append({'n':n,'r':row['r'],'e':row['e'],'meeting':name,
                         'target':list(target),'source_Q_clock':clock+offset,
                         'strict_original_bound':R,'strict_descent':no_increase,
                         'eight_ninth_payment':paying})
    out={'standing':'Author finite exact test; complete at incoming Q depth at most two only.',
         'checks':CHECKS,'modular_helper_checks':parent.checks,
         'elapsed_seconds':round(time.monotonic()-started,3),'cases':rows}
    (ROOT/'fixed_meetings.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='cases'},indent=2))
    print(json.dumps([{'n':x['n'],'meeting':x['meeting'],
                      'descent_depth':x['strict_descent']['depth'],
                      'paying_depth':x['eight_ninth_payment']['depth'],
                      'intermediates':x['strict_descent']['intermediate_count']}
                     for x in rows],indent=2))


if __name__ == '__main__':
    main()
