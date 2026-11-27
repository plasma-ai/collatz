"""First tests of the complete growing-width horizontal source image."""
import json
from pathlib import Path
import triangular_image as t
from tools import evidence_parser



def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('--quick retains the complete finite domain.', flush=True)
    t.OUTPUT.mkdir(exist_ok=True)
    cases = [(d, s, kind) for kind in ('ramp', 'half')
             for d, s in ((6, 3), (8, 4), (8, 8), (12, 6), (12, 12), (16, 8))
             if kind != 'half' or (d, s) not in ((12, 12), (16, 8))]
    results = []
    for d, s, kind in cases:
        value = t.trial(d, 0, 1, kind, extra=s)
        results.append(value)
        (t.OUTPUT / 'triangular_band.json').write_text(json.dumps({'checks': t.CHECKS, 'cases': results}, indent=2)+'\n')
        print(json.dumps({k: value[k] for k in ('D', 's', 'N', 'V', 'source', 'seconds')} | {
            'rank': value['raw_image']['rank'],
            'raw_gain': value['raw_image']['root_free_gain'],
            'odd_gain': value.get('odd_image', {}).get('root_free_gain'),
            'binary_index': value.get('binary_index_exponent')}, sort_keys=True), flush=True)
    (t.OUTPUT / 'triangular_band.json').write_text(json.dumps({'checks': t.CHECKS, 'cases': results}, indent=2)+'\n')
    print(json.dumps({'checks': t.CHECKS, 'cases': len(results)}), flush=True)
    return t.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
