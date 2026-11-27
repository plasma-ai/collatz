"""Optional exact discovery replays; outputs under evidence/output/ are disposable."""

import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', required=True,
                        choices=['cofactor', 'distinct_roots', 'shared_root', 'third_probe', 'global'])
    args = parser.parse_args()
    if args.mode == 'cofactor':
        from cofactor_probe import main as run
    elif args.mode == 'distinct_roots':
        from distinct_root_search import main as run
    elif args.mode == 'shared_root':
        from shared_root_search import main as search
        def run():
            return search(20000)
    elif args.mode == 'third_probe':
        from third_state_probe import main as run
    else:
        from global_shadow_search import main as run
    run()


if __name__ == '__main__':
    main()
