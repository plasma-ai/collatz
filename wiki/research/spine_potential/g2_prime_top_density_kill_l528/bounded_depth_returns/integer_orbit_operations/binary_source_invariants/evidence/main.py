"""Check binary-source ranking certificates, recodings and repair witnesses."""
from tools import Checker, evidence_parser
from util import fixtures, ranks, recodings, source_prices


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for label, check in (
        ("both lifts at fourteen retained levels and the nine-block source", source_prices.verify),
        ("normal forms, digit pumps and exact window certificates", ranks.verify),
        ("run products, affine recodings, nonlinear prices and native controls", recodings.verify),
        ("extra block maps and positive zero-line controls", fixtures.verify),
    ):
        try:
            check()
            checker.check(label, True)
        except Exception as error:
            checker.check(label, False, str(error))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
