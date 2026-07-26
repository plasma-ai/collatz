-- EXPECT: Collatz.probeExtern (Collatz.AuditSelfTestProbe): has @[extern]
-- @[extern] binds a foreign implementation; the audit must reject it.
@[extern "collatz_probe_extern"]
def Collatz.probeExtern (n : Nat) : Nat := n
