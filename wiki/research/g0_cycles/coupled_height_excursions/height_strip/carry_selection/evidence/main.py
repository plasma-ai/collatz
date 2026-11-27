"""Check carries, source graphs, full-conductor controls and repair tests."""

from tools import evidence_parser
from util import carry_checks, flow_checks, full_m_checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    carry_checks.run_checks()
    flow_checks.run_checks()
    full_m_status = full_m_checks.run_checks()
    return max(carry_checks.CHECKER.finish(), full_m_status)


if __name__ == '__main__':
    raise SystemExit(main())
