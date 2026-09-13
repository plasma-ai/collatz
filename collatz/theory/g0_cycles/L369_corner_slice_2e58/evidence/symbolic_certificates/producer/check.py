"""Replay one sufficient producer manifest without repeating discovery.

V1 retains its fixed h50/h54 inputs. V2 requires the actual complete h55 pair
through --input-meta and --input-witnesses. Every process derives fresh exact
constants and runs all nine stages; there is no production bypass.
"""

import argparse
from pathlib import Path
import signal
import sys

from util.h55_input import MANIFEST_BYTE_LIMIT
from util.validate import ValidationFailure, check, load_manifest, validate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('--input-meta', type=Path)
    parser.add_argument('--input-witnesses', type=Path)
    args = parser.parse_args()
    signal.alarm(1100)
    try:
        manifest = load_manifest(args.manifest)
        if type(manifest) is dict and manifest.get('format') == 'symbolic_prefix_certificates/2':
            try:
                size = args.manifest.stat().st_size
            except OSError as error:
                raise ValidationFailure(1, 'manifest', str(error)) from error
            check(size <= MANIFEST_BYTE_LIMIT, 1, 'manifest', 'h55 manifest byte limit exceeded')
        report = validate(manifest, input_meta=args.input_meta,
                          input_witnesses=args.input_witnesses)
        print(report['accept'])
        return 0
    except ValidationFailure as error:
        print(error)
        return error.exit_code


if __name__ == '__main__':
    sys.exit(main())
