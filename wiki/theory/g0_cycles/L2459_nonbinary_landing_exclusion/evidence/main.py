"""Exact L2459 count separation and complete ordinary finite remainders.

Default and --quick have identical complete scope. Allow about ten seconds
and 256 MiB. The analytic reductions are in the owning proof.
"""
from pathlib import Path
from runpy import run_path
from tools import evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    here=Path(__file__).resolve().parent
    root=here.parents[4]
    helper=root/'wiki/research/g0_cycles/integral_return_folding/evidence/util/return_certificates.py'
    lib=run_path(str(helper))
    require=lib['require']
    first=run_path(str(here/'util/two_valley_exclusion.py'),init_globals={'require':require})['main']()
    require(first['positive_count_cells']==828 and first['presented_words_checked']==215938,
            'complete two-valley domain')
    second=run_path(str(here/'util/repeated_run_exclusion.py'),init_globals={'require':require})['main']()
    require(second['expanding_finite_presentations']==973 and second['contracting_controls']==2062,
            'complete repeated-interior domain')
    lib['native_controls']()
    lib['ordinary_open_control']()
    print(first)
    print(second)
    return lib['CHECK'].finish()


if __name__=='__main__':
    raise SystemExit(main())
