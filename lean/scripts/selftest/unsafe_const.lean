-- EXPECT: Collatz.probeUnsafe (Collatz.AuditSelfTestProbe): unsafe constant
-- An unsafe constant must fail the audit.
unsafe def Collatz.probeUnsafe : Nat := 0
