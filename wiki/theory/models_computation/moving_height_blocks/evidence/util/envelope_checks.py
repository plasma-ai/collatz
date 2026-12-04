"""Obligations for L9757-L9762; exact outputs are rebuilt, never consumed."""
import json
from pathlib import Path

from .inverse_envelope import checks as inverse_checks
from .source_folds import fold_checks, paired_checks
from .residue_expanders import checks as expander_checks
from .power_crossing_twenty_one import checks as crossing_checks
from .merger_panels import checks as panel_checks


def phases(quick=False):
    out = Path(__file__).resolve().parents[1]/'output'/'envelopes'

    def save(name, operation):
        result = operation()
        out.mkdir(parents=True, exist_ok=True)
        (out/(name+'.json')).write_text(json.dumps(result, indent=2)+'\n')
        print(f'  rebuilt {name}', flush=True)

    return [(name, lambda name=name, operation=operation: save(name, operation))
            for name, operation in (
                ('complete inverse envelopes', lambda: inverse_checks(quick)),
                ('first-run native source folds', lambda: fold_checks(quick)),
                ('greedy counterexample and paired carries', paired_checks),
                ('fixed-residue native expanders', lambda: expander_checks(quick)),
                ('twenty-one-block power-crossing guard', crossing_checks),
                ('native binomial merger panels', lambda: panel_checks(quick)),
            )]
