"""Exact rational certificate for L1411's symbolic cubic landing counterexample.

All inputs are embedded. No floating point, files, enormous powers, or
trajectory enumeration. Run from the repository root; runtime below one second.
The written proof supplies the finite parity-residue construction.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def log_bounds(z, terms=512):
    if not 0 < z < 1:
        raise ValueError("series argument must lie in (0,1)")
    square, power, total = z*z, z, Fraction(0)
    for j in range(terms):
        total += 2*power/(2*j+1)
        power *= square
    return total, total+2*power/((2*terms+1)*(1-square))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    length = int("20816638400272738047368492381060294533896172097625924359292341264797752249989287849839400689106668686909215")
    odds = int("13133836536070216578107364133782187951468730053797860331128520665822294009505732797871598129236098353038886")
    lo2, hi2 = log_bounds(Fraction(1, 3))
    lo3, hi3 = log_bounds(Fraction(1, 2))
    delta_lo = length*lo2-odds*hi3
    delta_hi = length*hi2-odds*lo3
    check.check("positive close multiplier gap", Fraction(1, 100) < length*delta_lo)
    check.check("upper multiplier gap", length*delta_hi < Fraction(11, 1000))
    check.check("centered tax lower bound", 100*odds > 63*length)
    check.check("length and one-sided word hypothesis",
                length > 10**100 and lo3 > 1 and length*delta_hi < lo3)
    check.check("input logarithm coefficient", hi2 < Fraction(6932, 10000))
    check.check("log seven bound", 3*hi2 < Fraction(21, 10))
    check.check("input logarithm bound",
                Fraction(6932, 10000)+Fraction(21, 100000) < Fraction(347, 500))
    check.check("threshold base", Fraction(100, 3)*32**2 < 2**32)
    check.check("threshold induction", 33**2 < 2*32**2)
    payment_rate = 24*Fraction(347, 500)**2*Fraction(11, 1000)
    check.check("payment constant", payment_rate == Fraction(3973497, 31250000))
    check.check("deficit constant", Fraction(13, 100)-payment_rate == Fraction(89003, 31250000))
    check.check("strict deficit", Fraction(13, 100)-payment_rate > Fraction(1, 400))
    print("Exact exponent and payment certificates passed; the orbit is defined symbolically in the proof.")
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
