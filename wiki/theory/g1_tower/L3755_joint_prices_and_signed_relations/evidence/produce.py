"""Optional exploratory Haar fits; never proof evidence.

Run from the repository root with --case=dependent or --case=independent.
The default dependent case uses source27 at 32768 and65536 Sobol points
and three cycle controls. The independent case uses source41 at midpoint
grids128,256,512. Both retain the literal inherited density, write only
ignored output/, and certify no Haar error, normalization or H1 bound.
"""
import argparse

from util import conditional, independent_tilts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case', choices=('dependent', 'independent'), default='dependent')
    args = parser.parse_args()
    if args.case == 'dependent':
        conditional.main()
    else:
        independent_tilts.main()


if __name__ == '__main__':
    main()
