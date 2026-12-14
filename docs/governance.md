# Governance Workflow

## Governing principle
The community's existing committee and rules remain authoritative. MCC is a recordkeeping, workflow, notification, and audit tool. It must not invent quorum, eligibility, voting thresholds, or appeal rules.

## Suggested configurable lifecycle
```text
Draft -> Submitted -> Under Review -> Approved for Voting
      -> Voting -> Decision Recorded -> Execution -> Archived
```
Alternative states may include Rejected, Returned, Withdrawn, Suspended, and Cancelled. Allowed transitions are configuration, not hard-coded assumptions.

## Versioned rules
Each proposal binds to an immutable rule-set version. A rule set may define voter eligibility and snapshot timing, quorum, approval threshold, abstention handling, voting window, tie handling, review/appeal steps, and result certification. No sample default is the community's actual rule. Rule changes require the authorized human process and a new version.

## Voting and decisions
Capture proposal ID, rule-set version, eligible-voter snapshot reference, voting window, ballot records/protected references, tally method, certified outcome, recorder, and timestamps. Decide confidentiality before enabling voting; if ballots are secret, separate ballot identity from published aggregates and tightly restrict raw ballot access.

## Decision is not execution
A recorded decision may create an execution item, but it does not automatically execute commands. The execution service separately checks operator permissions, scope, safety policy, and required confirmation.

Distinguish proposal submitted, review completed, vote completed, decision formally recorded, and implementation task completed.

## Corrections
Never silently overwrite a certified decision. Corrections create a superseding or voiding event with reason, actor, timestamp, and reference to the prior record. Preserve the original for authorized auditors.
