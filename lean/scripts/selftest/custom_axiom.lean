-- EXPECT: Collatz.probeAxiom (Collatz.AuditSelfTestProbe): is an axiom
-- A custom axiom declaration must fail the audit outright.
axiom Collatz.probeAxiom : True
