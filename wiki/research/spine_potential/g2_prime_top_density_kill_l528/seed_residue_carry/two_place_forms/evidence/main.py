"""Exact finite diagnostics for two-place auxiliary forms and source supply.

Default coverage: all three formal fixtures, complete specified positive
histories, bounded inverse searches, whole-stage identities, all 10920 binary
choice words through 13 stages, larger declared samples, and three map controls.
Uses integer and Fraction arithmetic. Floating logarithms label outputs only.
No finite test proves a general H2 supplier. See the adjacent _index.md.
"""
import json
from pathlib import Path
from time import monotonic

from tools import evidence_parser
from util import exceptions, hankel, macro_relations, stage_period
from util.checks import checker, need


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    results={}
    started=monotonic()
    try:
        results['hankel']=hankel.run()
        need(len(results['hankel']['actual'])==9, 'nine complete positive-source controls')
        print('Hankel and inverse diagnostics complete', flush=True)
        results['stage_period']=stage_period.run()
        need(len(results['stage_period']['two_choice'])==7, 'seven exact split-minimum domains')
        print('Whole-stage and split-minimum diagnostics complete', flush=True)
        results['macro_relations']=macro_relations.run(results['stage_period'])
        rows=results['macro_relations']['exhaustive']
        need(sum(r['words'] for r in rows)==10920, 'all binary words through thirteen stages')
        need(all(r['unresolved']==0 for r in rows), 'finite exhaustive banks have no common positive integer root')
        need(len(results['macro_relations']['samples'])==52, 'fifty-two larger declared samples')
        need(len(results['macro_relations']['controls'])==24, 'twenty-four signed and quinary samples')
        print('Binary relation diagnostics complete', flush=True)
        results['exceptions']=exceptions.run()
    except (ArithmeticError, ValueError, RuntimeError, KeyError, StopIteration) as error:
        checker.check('all declared obligations complete', False, str(error))
    output=Path(__file__).resolve().parent/'output'
    output.mkdir(exist_ok=True)
    (output/'results.json').write_text(json.dumps(results,indent=2)+'\n')
    print(f'Elapsed seconds: {monotonic()-started:.2f}',flush=True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
