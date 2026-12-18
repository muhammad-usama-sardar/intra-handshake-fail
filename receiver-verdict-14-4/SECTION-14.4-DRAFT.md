# Proposed Section 14.4 text — Receiver-Side Verdicts and Reliance Records

Status: contribution draft for draft-intra-handshake-fail, prepared
2026-12-18. Not submitted. Wording is offered for the editors to adopt,
adapt, or reject; normative language follows RFC 2119/8174 conventions
and can be softened if the document prefers informative text.

---

## 14.4. Receiver-Side Verdicts and Reliance Records

Attestation validity and justified reliance are different questions.
Evidence can verify while the binding it proves is weaker than the
reliance placed on it, while the authority behind it is unknown or
withdrawn, while reference values are missing, or while revocation
information is too old to trust. Section 14 notes that attestation is
not governability; this section makes the receiving party's decision
recordable, so that a later reader can tell these situations apart
without asking the party that decided.

A relying party SHOULD record, for each reliance decision, a verdict
from the following set, together with the reason codes and evidence
references that produced it:

- **ALLOW** — the evidence, binding level, authority, and freshness
  all support the reliance actually placed on them, and no condition
  or human decision is outstanding.
- **ALLOW_CONDITIONAL** — reliance is supportable only under a named
  condition whose receipt is not yet present (for example, a Level 2
  binding relied on as Level 2, with a post-handshake confirmation
  still to arrive). This verdict is not partial permission for an
  irreversible step: while the condition is outstanding, only
  reversible, logged preparation is in scope, and no effect token
  (Section 14.4.2) is issued. When a receipt matching the named
  condition arrives, the decision is re-evaluated and may become
  ALLOW; a receipt that does not match is REFUSE.
- **ESCALATE** — the evidence is complete, but policy requires a
  named human to decide, within a stated deadline. ESCALATE is not a
  statement that evidence is missing; if the reviewer or the deadline
  is not named, the verdict is NOT EVALUABLE instead.
- **STALE** — the material was once usable but is no longer current:
  evidence past its validity, a revocation cache older than its bound,
  an expired verifier qualification, or a decision deadline that has
  passed. A timeout MUST NOT be recorded as, or converted into, an
  automatic ALLOW.
- **NOT EVALUABLE** — the receiver cannot establish what it would be
  relying on: reference values missing, authority unknown, verifier
  unreachable, evidence incomplete, a required binding level above the
  level actually proven (without a false claim), or a condition or
  reviewer left unnamed. Missing evidence MUST NOT be recorded as a
  pass, and MUST NOT be conflated with positive evidence against
  reliance, because the remedy differs: supply the missing material.
- **REFUSE** — positive evidence against reliance: authority
  withdrawn, a binding claim exceeding the level proven (including
  relayed evidence from another machine presented as local), a
  condition receipt that does not match its condition, or a human
  denial at any point.

When several verdicts apply, the recorded verdict is the first in
this priority order:

    REFUSE > NOT EVALUABLE > STALE > ESCALATE >
    ALLOW_CONDITIONAL > ALLOW

### 14.4.1. The reliance record

The record states, at minimum: the subject and session the decision
was bound to; the binding level proven and the level relied on; the
evidence appraised, by digest; what was missing, stale, negative, or
incomplete; the authority and reference-value sources consulted and
their age; the verdict and reason codes; and the time of decision.
The original attestation result and the reliance decision are
recorded separately: a valid result does not by itself establish
that reliance was justified, and a decision not to rely does not
rewrite the result. Attribution is unchanged in either case.

Qualification is part of the record, not an assumption. The verifier,
reference-value provider, and platform each have a qualification
state (current, expired, withdrawn, unknown) with its own validity
window; an expired qualification reads STALE and an unknown one
NOT EVALUABLE, even when the Evidence itself verifies.

Re-evaluation does not overwrite history. When new evidence arrives —
for example, post-handshake (expat) confirmation after an
intra-handshake decision — the receiver records a new verdict linked
to the previous one, stating what changed. A decision that was
NOT EVALUABLE can become ALLOW on the new material while the earlier
record remains readable as it stood.

### 14.4.2. Stacked gates and the commit point

A condition and a human decision can be outstanding at the same time.
In that stacked case the verdict is ESCALATE, not
ALLOW_CONDITIONAL: the human gate dominates, and conditional release
is never reached while a person still has to decide. The transitions
follow from the priority order. If the condition receipt arrives
first, the verdict remains ESCALATE. If the human approves first, it
drops to ALLOW_CONDITIONAL. When both are satisfied, it becomes
ALLOW. A denial at any point is REFUSE, and a passed deadline is
STALE.

Neither pending gate permits an irreversible step. The mechanism is
an effect token: a capability, checked by the execution gateway at
the commit point, that exists only when every gate is satisfied —
condition receipt present and matching, named reviewer approval
recorded, evidence still fresh. While any gate is pending, no token
is issued and only reversible, logged preparation is in scope, so a
reviewer hold or denial before the commit point stops the action
with nothing to undo. This is what lets the reviewing person remain
able to stop the action before it becomes irreversible: the stop is
structural (no token), not a race against an already-running effect.

### 14.4.3. Worked rows

The following rows illustrate the mapping; a machine-readable vector
set accompanies this contribution so other implementations can check
their reading row by row.

| Situation | Verdict |
|---|---|
| Level 3 claimed, only intra-handshake binding proven | REFUSE |
| Level 1 proven, Level 2 relied on, no false claim | NOT EVALUABLE |
| Level 2 proven and relied on as Level 2, confirmation pending | ALLOW_CONDITIONAL |
| Post-handshake G3, fresh, authority covers | ALLOW |
| Evidence valid, authority withdrawn / unknown | REFUSE / NOT EVALUABLE |
| Evidence expired, or revocation cache stale | STALE |
| Reference values missing, or verifier unreachable | NOT EVALUABLE |
| Condition receipt missing and human decision pending | ESCALATE |
| Human approves, receipt still missing | ALLOW_CONDITIONAL |
| Both gates satisfied | ALLOW |
| Denial at any point; receipt mismatch | REFUSE |
| Deadline passes while gates pending | STALE |
| Re-evaluated on new expat evidence | new verdict, prior preserved |

---

## Editor notes (not part of the proposed text)

- The six values are a profile, not a claim about the draft's core:
  ALLOW / REFUSE / NOT EVALUABLE / STALE carry the decision;
  ALLOW_CONDITIONAL and ESCALATE name the two pending-gate states
  Eva's question separates. If editors prefer four values, the two
  pending states can be reason codes under NOT EVALUABLE — but the
  stacked-gate ordering and the no-token rule should stay explicit,
  because that is the part implementers get wrong.
- Reason codes are named in prose (authority-withdrawn,
  binding-claim-exceeds-proven, reference-values-missing,
  revocation-cache-stale, condition-receipt-missing,
  human-decision-pending, deadline-passed, …); a registry table can
  be added if editors want machine-readable codes in-document.
- Nothing here re-litigates the binder analysis: the verdict layer
  records what a receiver did with whatever binding was actually
  proven, including during migration to post-handshake attestation.
