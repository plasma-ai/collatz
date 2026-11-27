"""Optional discovery; outputs are not evidence until exact replay succeeds.

Choose --method cegis, full, or fixed, followed by that tool's options.
cegis/full default to the ignored evidence/output directory; fixed requires
--out. UNKNOWN is preserved. This program is not a verification entry point.
"""

import argparse
import sys

from util import cegis, radix, synthesis


def main():
    parser = argparse.ArgumentParser(__doc__, add_help=False)
    parser.add_argument('--method', choices=['cegis', 'full', 'fixed'], required=True)
    args, remaining = parser.parse_known_args()
    sys.argv = [sys.argv[0], *remaining]
    return {'cegis': cegis.main, 'full': synthesis.main, 'fixed': radix.main}[args.method]()


if __name__ == '__main__':
    main()
