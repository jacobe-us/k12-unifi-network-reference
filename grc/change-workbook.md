# Network change and recovery worksheet

Copy this worksheet into a private ticket. Replace the fictional priorities and dates with your own. Keep controller exports, logs and addresses in approved private storage.

## Remediation queue

| Finding | First action | Owner | Target | State | Close when |
|---|---|---|---|---|---|
| 2 · Shared staff and student network | Inventory shared classroom services | Network lead | Week 1 | Proposed | Both roles pass the application and isolation tests |
| 3 · Displays on server network | Pilot one spare display | Classroom IT | Week 2 | Proposed | Casting works and unrelated server access is denied |
| 4 · Management reachability | Define approved administration sources | Infrastructure lead | Week 3 | Proposed | Approved access works and ordinary clients are denied |
| 5 · Filtering coverage | Verify each in-scope SSID | Site technician | Week 1 | Unverified | Approved filter test and ordinary learning site both behave as expected |

Numbers refer to the [fictional findings](../example-school/07-gap-assessment.md). Each row needs a separate decision before rollout.

## Change request

- Ticket, owner, approver, maintenance window and rollback deadline —
- Affected rooms, roles, services and communication plan —
- Current assignment, proposed change and dependencies —
- Baseline results, recovery contact and alternate management path —
- Backup date, software version, private storage reference and last recovery rehearsal —

## Pilot one display

1. Record the original assignment and confirm that a teacher can cast before the change. Capture a current configuration backup and verify that the recovery owner can retrieve it.
2. Confirm DHCP, DNS, time, filtering and required discovery services for the pilot. Keep another display unchanged as a comparison.
3. Change only the spare display's assignment. Confirm its network, repeat casting and run the relevant [access tests](../example-school/topology.md).
4. Stop if administration is lost, casting fails, an unexpected service becomes reachable or the rollback deadline arrives. Restore the original assignment and any policies changed for this pilot. Recheck the baseline.
5. If reversal fails, escalate to the recovery owner. Review the impact on unrelated changes before any full restore. Rehearse restoration on an isolated compatible system and record the result.

## Decision record

| Test and time | Expected | Observed | Evidence reference | Owner | Decision |
|---|---|---|---|---|---|
| Classroom casting | Presentation starts and stops | Pending | Pending | Classroom IT | Hold |

Record the final scope, outstanding exceptions and follow-up date. Expand only after the owner reviews the evidence and confirms recovery readiness.

[Return to overview](../README.md)
