"""Optional exact discovery of complete-source contact certificates.

Run from the repository root; redirect JSON output to ignored scratch.
The default is one modest regular homogeneous test. No cofinal claim follows.
"""
from pathlib import Path
import argparse
import json
import sys

REPO = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(REPO))
from util.homogeneous import short_relations
from util.weighted import section
from util.sources import coefficients


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kind',default='tm',choices=[
        'tm','per2','shallow','critical_h1','critical_log','subcritical_log',
        'sparse_bank','digit_minus_seven','plus_cycle'])
    parser.add_argument('--degree',type=int,default=80)
    parser.add_argument('--weighted',action='store_true')
    args = parser.parse_args()
    if args.degree < 10:
        parser.error('degree must be at least ten')
    if args.weighted:
        bank = {'sparse_bank':-7,'digit_minus_seven':-7,'plus_cycle':-1}.get(args.kind)
        row = section(args.kind,args.degree,17*args.degree//10,True,args.degree//5,
                      lambda n:coefficients(args.kind,n),bank)
    else:
        row = short_relations(args.kind,args.degree,args.degree//5)
    print(json.dumps(row,separators=(',',':')))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
