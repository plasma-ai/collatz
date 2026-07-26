-- EXPECT: Collatz.L9996.refutation: type is not syntactically ¬Collatz.L9996.statement
-- A refutation whose type is not syntactically ¬statement must fail
-- the shape check.
def Collatz.L9996.statement : Prop := False
theorem Collatz.L9996.refutation : True := trivial
