---
name: theory/models_computation/unit_return_trace/L8160_unit_carry_height_complex
title: "The exact unit carry lift and its finite height complex"
desc: "The exact unit carry lift and its finite height complex."
id: "L8160"
statement: "Let m>=3 be odd, q_i>=2 even with gcd(q_i,m)=1, L y=(q_i y_(i+1)-m y_i)_i, D0=|product q_i-m^r|!=0, Lambda=L^(-1)Z^r, G=Lambda/Z^r, and x=L^(-1)(c1)>0 for c in {1,-1}. Then G is cyclic of order D0. With coordinate fractional representatives rho(g), u=[x], and d=ord(u), literal addition is U(g,n)=(g+u,n+kappa(g)), kappa(g)=x+rho(g)-rho(g+u)>=0 integral, and sum_(j=0)^(d-1) kappa(g+ju)=dx. Its weighted phase operator has det(I-zU_t)=(1-z^d t^(dx))^(D0/d). The cubical positive orthants, quotiented by all cells whose minimum vertex is above an actual-height upper face y_i=H for integer H>=1, carry a boundary-compatible U. This finite relative complex is acyclic and U^(d(H+1))=0. Its ordinary degree traces are zero. The actual upper-face vertex exit counts after d inputs are E_J(H+1,dx)+(D0-1)E_J(H,dx), with E_J(w,p)=product_(i in J)min(p_i,w)*product_(i not in J)max(w-p_i,0)."
status: "proved"
depends_on: ["L8148"]
tier: 0
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# The exact unit carry lift and its finite height complex

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8160_unit_carry_height_complex/_proof|_proof]]: Exact argument, finite certificates, and scope.

***

Let m>=3 be odd, q_i>=2 even with gcd(q_i,m)=1, L y=(q_i y_(i+1)-m y_i)_i, D0=|product q_i-m^r|!=0, Lambda=L^(-1)Z^r, G=Lambda/Z^r, and x=L^(-1)(c1)>0 for c in {1,-1}. Then G is cyclic of order D0. With coordinate fractional representatives rho(g), u=[x], and d=ord(u), literal addition is U(g,n)=(g+u,n+kappa(g)), kappa(g)=x+rho(g)-rho(g+u)>=0 integral, and sum_(j=0)^(d-1) kappa(g+ju)=dx. Its weighted phase operator has det(I-zU_t)=(1-z^d t^(dx))^(D0/d). The cubical positive orthants, quotiented by all cells whose minimum vertex is above an actual-height upper face y_i=H for integer H>=1, carry a boundary-compatible U. This finite relative complex is acyclic and U^(d(H+1))=0. Its ordinary degree traces are zero. The actual upper-face vertex exit counts after d inputs are E_J(H+1,dx)+(D0-1)E_J(H,dx), with E_J(w,p)=product_(i in J)min(p_i,w)*product_(i not in J)max(w-p_i,0).

The weighted phase trace and finite relative trace are different objects. Constructing the latter does not solve the required signed height-boundary separator.

## Evidence and standing

Author-recorded tier 0. [[theory/models_computation/unit_return_trace/L8160_unit_carry_height_complex/_proof|The proof gives the argument and its exact hypotheses]].
[[research/models_computation/unit_return_trace/height_carry/evidence/_index|The shared evidence reconstructs the finite certificates and exact controls]].
No independent review or Lean warrant is asserted. Any use of the effective
irrationality measure retains the published-source qualification stated on L328.

## Roadmap

The stated result is complete at author level.
[[research/models_computation/unit_return_trace/height_carry/_index|The complete cycle-exclusion sketch marks the remaining wide-word and signed-boundary gap]].
