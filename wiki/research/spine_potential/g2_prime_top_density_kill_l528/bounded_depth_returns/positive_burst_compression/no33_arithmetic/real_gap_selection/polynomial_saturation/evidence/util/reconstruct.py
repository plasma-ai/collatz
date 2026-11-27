"""Optional exact construction experiments; the default checker uses witnesses.

These commands can be slower than witness verification. Output paths, when
provided, should be in the owner's ignored evidence/output directory.
"""

import argparse
import json

from flint import ctx

from canonical import run as canonical
from corner import run as corner
from joint_selection import run as joint

ctx.threads = 1


def main():
    parser = argparse.ArgumentParser(__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('canonical', 'joint'):
        child = commands.add_parser(name)
        child.add_argument('n', type=int)
        child.add_argument('word', choices=['center', 'tm', 'edge', 'ramp'])
        if name == 'joint':
            child.add_argument('degree', type=int)
        else:
            child.add_argument('--min-primes', type=int, default=1,
                               help='delay rational reconstruction; exact checks are unchanged')
        child.add_argument('--output', help='optional complete exact witness path')
    child = commands.add_parser('corner')
    child.add_argument('n', type=int)
    child.add_argument('width', type=int)
    args = parser.parse_args()
    if args.command == 'canonical':
        result = canonical(args.n, args.word, args.output, args.min_primes)
    elif args.command == 'joint':
        result = joint(args.n, args.word, args.degree, args.output)
    else:
        result = corner(args.n, args.width)
    print(json.dumps(result))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
