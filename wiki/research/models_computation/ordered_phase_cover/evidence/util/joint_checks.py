"""Declared finite checks for norms, returns, majorants and native spacing."""
from __future__ import annotations

from fractions import Fraction
import json
from pathlib import Path

from .core import require
from .joint_majorant import controls, induction_tests, joint_energy, rank_boundary
from .native_clusters import cluster, combinatorial_countermodels
from .norm_checks import band_census, dimension_countermodel, native_norm_controls, norm_escape
from .support_spacing import all_one_bit, span_for_cluster

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def return_checks():
    native_norm_controls()
    rows = controls()
    by_name = {row['name']: row['returned'] for row in rows}
    require(by_name['wide_word']['selected']==13 and
            by_name['wide_word']['return_times']==[1,2,11,281], 'complete wide return partition')
    require(by_name['prime_word']['selected']==7 and
            by_name['prime_word']['return_times']==[1,2,299], 'complete prime return partition')
    require(by_name['wide_word']['all_cyclic_gcds']==1 and
            by_name['prime_word']['all_cyclic_gcds']==929, 'both original witness gcds')
    induction_tests()


def shell_checks(quick=False):
    cells = [(17,27),(41,65),(306,485)]
    if not quick:
        cells.append((15601,24727))
    for r,A in cells:
        row = joint_energy(r,A)
        bound = Fraction(int(row['upper_num']),int(row['upper_den']))
        require(bound<r and row['points']==[] and row['counts'][0]==0,
                'exact finite shell-majorant exclusion')
        require(all(a<=b for a,b in zip(row['counts'],row['counts'][1:])),
                'nested positive shell counts')
        if r==15601:
            require(bound<1, 'large-cell positive majorant below one')
        if r==17:
            require(row['counts'][1]==3 and 3*512*729>1536*497,
                    'coefficient-one mean shell bound fails')
        print('  native shell bound:',r,A,float(bound),flush=True)


def spacing_checks(quick=False):
    expected = {17:(418,2688), 41:(1526,57024),
                306:(6594,293827824), 15601:(29098,437659449163776)}
    for r,A in [(17,27),(41,65),(306,485),(15601,24727)]:
        if quick and r==15601:
            continue
        row=all_one_bit(r,A)
        require((row['tested'],row['minimum']['d'])==expected[r] and row['number_within_W']==0,
                'complete signed one-bit scan')
    rows=json.loads((ASSETS/'native_clusters.json').read_text())
    for row in rows:
        # Recheck every retained multi-bit pair even in quick mode.
        span_for_cluster(row)
        if quick and row['r']==15601:
            continue
        actual=cluster(row['r'],row['A'])
        for key in ['rank','s0','M','n','W','Q','E2','E3','CRT_points',
                    'largest_translated_cluster','points','pair_distances','any_joint_one_bit_pair']:
            require(actual[key]==row[key], 'complete selected-class cluster reconstruction: '+key)
    combinatorial_countermodels()


def tests(quick=False):
    return [
        ('full-conductor native returns and all controls', return_checks),
        ('corrected rank-boundary norm and exact counterexample', rank_boundary),
        ('band norm finite domain and specific-root comparison', lambda: band_census(quick)),
        ('retained three-interval exact norm escape', norm_escape),
        ('separate-adic-count countermodel', dimension_countermodel),
        ('positive native CRT shell majorants', lambda: shell_checks(quick)),
        ('native one-bit and full-support spacing with extraction failures', lambda: spacing_checks(quick)),
    ]
