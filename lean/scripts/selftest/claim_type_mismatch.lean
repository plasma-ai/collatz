-- EXPECT: Collatz.L9999.claim: type is not syntactically Collatz.L9999.statement
-- A claim whose type is defeq to, but not syntactically, the
-- statement constant must fail the shape check.
def Collatz.L9999.statement : Prop := True
theorem Collatz.L9999.claim : True := trivial
