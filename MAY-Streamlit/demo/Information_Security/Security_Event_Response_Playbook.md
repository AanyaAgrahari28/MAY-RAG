Security Event Response Playbook

This playbook directs response to suspected or confirmed security events. It owns technical triage, containment, evidence, severity, and incident coordination. Legal Compliance owns the decision on external notification or legal response.

| **Metadata**      | **Value**                                                                                                                                                           |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Document ID       | SEC-PRC-002                                                                                                                                                         |
| Department        | Information Security                                                                                                                                                |
| Document Type     | Procedure                                                                                                                                                           |
| Sensitivity       | Restricted                                                                                                                                                          |
| Version           | 2.1                                                                                                                                                                 |
| Effective Date    | 1 April 2026                                                                                                                                                        |
| Owner             | Security Response Manager                                                                                                                                           |
| Review Cycle      | Annual; next review due 1 April 2027                                                                                                                                |
| Related Documents | Identity and Privileged Access Standard; Information Classification and Handling Policy; Privacy and Data Governance Policy; Customer Support Case Management Guide |

# Scope and ownership

This playbook applies to security events affecting Company systems, identities, or information. It coordinates with but does not replace service-recovery or legal-notification authority.

# Responsibilities

| **Role**                    | **Responsibility**                                                           |
| --------------------------- | ---------------------------------------------------------------------------- |
| Security incident commander | Sets severity, coordinates containment, and maintains the event timeline.    |
| Technical lead              | Investigates affected systems and executes approved containment.             |
| Legal Compliance lead       | Assesses notification, contractual, and preservation obligations.            |
| Customer communication lead | Delivers approved customer updates without speculating about cause or scope. |

# Intake and severity

Any person who suspects account compromise, malware, unauthorized access, sensitive-data exposure, or security-control failure reports it immediately to Security. SEV 1 covers confirmed material compromise, probable Restricted-data exposure, or broad service disruption. SEV 2 covers a credible threat with contained impact. SEV 3 covers limited or unconfirmed impact.

Security acknowledges SEV 1 immediately, SEV 2 within 30 minutes, and SEV 3 within one business day. Severity is revised as evidence improves, with the reason recorded in the incident timeline.

# Contain while preserving evidence

The technical lead isolates affected identities, credentials, hosts, sessions, or integrations using the least disruptive action that stops further harm. Before a destructive action, the team captures relevant time, system, event identifiers, and immutable log references where practical.

Do not delete logs, reimage a device, or rotate an identity without recording why it is necessary. Where immediate safety requires action, preserve what is available and document the action immediately afterward.

# Handle customer data events

If an event may involve customer data, the incident commander contacts Legal Compliance within one hour of confirmation and identifies the service, customer scope if known, data class, access path, and preservation steps. Customer Support and Customer Success may help identify contacts but do not independently assess notification duty.

No one sends a customer, regulator, or public notification without Legal Compliance approval. The incident record distinguishes confirmed facts, open questions, and working hypotheses.

# Coordinate updates and decisions

For SEV 1, the incident commander publishes an internal status every 30 minutes until stable. For SEV 2, the interval is two hours. Updates state impact, actions taken, current risk, next decision point, and owner. The customer communication lead uses the approved summary and records recipients.

A response decision that accepts residual risk must name the accountable executive and the time by which the risk will be reassessed.

# Recover and verify

Recovery restores the service or control to a known-good state and checks that containment did not create a separate exposure. The technical lead validates authentication, logging, monitoring, affected data path, and customer-facing behaviour as applicable. A release or change performed during response is documented under the emergency path.

The incident commander may close the active response only when the immediate threat is contained, stakeholders know the current state, and a responsible owner accepts the remaining follow-up items.

# Review improve and retain

Security holds a retrospective within ten business days for SEV 1 and SEV 2 events. The review separates root cause, contributing conditions, control gaps, and improvement actions. It is not a performance evaluation. Security records action owners and due dates, then reports overdue material items through the Enterprise Risk and Policy Exception Framework.

Incident timelines, evidence references, decisions, and approved communications are retained for five years. Legal holds supersede normal deletion.

# Decision table

| **Severity** | **Illustrative condition**                                                              | **Acknowledgement**   | **Update cadence**     |
| ------------ | --------------------------------------------------------------------------------------- | --------------------- | ---------------------- |
| SEV 1        | Confirmed material compromise, likely Restricted-data exposure, or broad service impact | Immediately           | Every 30 minutes       |
| SEV 2        | Credible threat with contained impact                                                   | Within 30 minutes     | Every 2 hours          |
| SEV 3        | Limited or unconfirmed impact                                                           | Within 1 business day | As agreed by commander |

# Worked examples

Example: A compromised administrator token is detected in a public location. Security invalidates the token, checks related sessions and audit events, and opens a SEV 2 incident. If access to customer data is confirmed, Legal Compliance joins within one hour and assesses the customer-data path.

Example: A support agent receives a customer report of unexpected data visibility. The agent records the case and hands it to Security immediately. The agent does not attempt to validate the report by browsing other customer records.

# Records and exceptions

Security preserves the incident timeline, evidence references, decisions, communications approval, and follow-up actions for five years. Legal holds apply immediately when Legal Compliance directs preservation.

# Operational control annexes

The following annexes expand the document's operating requirements for security event response playbook. They are part of this document's control baseline and are intended for the roles named above; they do not transfer ownership to a related policy.

## Intake and severity Intake and boundary check

For the intake and severity portion of a suspected security event or confirmed compromise, the assigned owner first verifies that the request is in scope and that its source, affected people or systems, and desired outcome are known. The owner records the current state rather than relying on a verbal summary. This prevents later reviewers from mistaking an assumption for an approved fact.

The intake must be linked to the security incident timeline and include the initiating date, accountable person, applicable classification or sensitivity, and any upstream dependency. If key facts are missing, the request is returned for completion; it is not advanced merely because a deadline exists.

## Contain while preserving evidence Intake and boundary check

For the contain while preserving evidence portion of a suspected security event or confirmed compromise, the assigned owner first verifies that the request is in scope and that its source, affected people or systems, and desired outcome are known. The owner records the current state rather than relying on a verbal summary. This prevents later reviewers from mistaking an assumption for an approved fact.

The intake must be linked to the security incident timeline and include the initiating date, accountable person, applicable classification or sensitivity, and any upstream dependency. If key facts are missing, the request is returned for completion; it is not advanced merely because a deadline exists.

## Handle customer data events Intake and boundary check

For the handle customer data events portion of a suspected security event or confirmed compromise, the assigned owner first verifies that the request is in scope and that its source, affected people or systems, and desired outcome are known. The owner records the current state rather than relying on a verbal summary. This prevents later reviewers from mistaking an assumption for an approved fact.

The intake must be linked to the security incident timeline and include the initiating date, accountable person, applicable classification or sensitivity, and any upstream dependency. If key facts are missing, the request is returned for completion; it is not advanced merely because a deadline exists.

## Coordinate updates and decisions Intake and boundary check

For the coordinate updates and decisions portion of a suspected security event or confirmed compromise, the assigned owner first verifies that the request is in scope and that its source, affected people or systems, and desired outcome are known. The owner records the current state rather than relying on a verbal summary. This prevents later reviewers from mistaking an assumption for an approved fact.

The intake must be linked to the security incident timeline and include the initiating date, accountable person, applicable classification or sensitivity, and any upstream dependency. If key facts are missing, the request is returned for completion; it is not advanced merely because a deadline exists.

## Recover and verify Intake and boundary check

For the recover and verify portion of a suspected security event or confirmed compromise, the assigned owner first verifies that the request is in scope and that its source, affected people or systems, and desired outcome are known. The owner records the current state rather than relying on a verbal summary. This prevents later reviewers from mistaking an assumption for an approved fact.

The intake must be linked to the security incident timeline and include the initiating date, accountable person, applicable classification or sensitivity, and any upstream dependency. If key facts are missing, the request is returned for completion; it is not advanced merely because a deadline exists.

## Review improve and retain Intake and boundary check

For the review improve and retain portion of a suspected security event or confirmed compromise, the assigned owner first verifies that the request is in scope and that its source, affected people or systems, and desired outcome are known. The owner records the current state rather than relying on a verbal summary. This prevents later reviewers from mistaking an assumption for an approved fact.

The intake must be linked to the security incident timeline and include the initiating date, accountable person, applicable classification or sensitivity, and any upstream dependency. If key facts are missing, the request is returned for completion; it is not advanced merely because a deadline exists.

## Intake and severity Decision and approval rule

The decision for intake and severity is made by Security incident commander and Legal Compliance lead. The approver checks whether the proposed action stays within the authority, threshold, and timing stated in this document. A decision that changes customer impact, data scope, financial exposure, or privileged access is treated as a new decision rather than an informal extension.

The requested timing is immediate for SEV 1 or one hour for confirmed customer-data impact. If the action cannot meet that timing safely, the owner records the available alternatives, the consequence of delay, and the person who accepts residual risk. Approval evidence is attached to the security incident timeline before execution unless an emergency path explicitly permits a retrospective record.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Intake and severity; detected through the stated suspected security event or confirmed compromise path                                            |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Contain while preserving evidence Decision and approval rule

The decision for contain while preserving evidence is made by Security incident commander and Legal Compliance lead. The approver checks whether the proposed action stays within the authority, threshold, and timing stated in this document. A decision that changes customer impact, data scope, financial exposure, or privileged access is treated as a new decision rather than an informal extension.

The requested timing is immediate for SEV 1 or one hour for confirmed customer-data impact. If the action cannot meet that timing safely, the owner records the available alternatives, the consequence of delay, and the person who accepts residual risk. Approval evidence is attached to the security incident timeline before execution unless an emergency path explicitly permits a retrospective record.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Contain while preserving evidence; detected through the stated suspected security event or confirmed compromise path                              |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Handle customer data events Decision and approval rule

The decision for handle customer data events is made by Security incident commander and Legal Compliance lead. The approver checks whether the proposed action stays within the authority, threshold, and timing stated in this document. A decision that changes customer impact, data scope, financial exposure, or privileged access is treated as a new decision rather than an informal extension.

The requested timing is immediate for SEV 1 or one hour for confirmed customer-data impact. If the action cannot meet that timing safely, the owner records the available alternatives, the consequence of delay, and the person who accepts residual risk. Approval evidence is attached to the security incident timeline before execution unless an emergency path explicitly permits a retrospective record.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Handle customer data events; detected through the stated suspected security event or confirmed compromise path                                    |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Coordinate updates and decisions Decision and approval rule

The decision for coordinate updates and decisions is made by Security incident commander and Legal Compliance lead. The approver checks whether the proposed action stays within the authority, threshold, and timing stated in this document. A decision that changes customer impact, data scope, financial exposure, or privileged access is treated as a new decision rather than an informal extension.

The requested timing is immediate for SEV 1 or one hour for confirmed customer-data impact. If the action cannot meet that timing safely, the owner records the available alternatives, the consequence of delay, and the person who accepts residual risk. Approval evidence is attached to the security incident timeline before execution unless an emergency path explicitly permits a retrospective record.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Coordinate updates and decisions; detected through the stated suspected security event or confirmed compromise path                               |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Recover and verify Decision and approval rule

The decision for recover and verify is made by Security incident commander and Legal Compliance lead. The approver checks whether the proposed action stays within the authority, threshold, and timing stated in this document. A decision that changes customer impact, data scope, financial exposure, or privileged access is treated as a new decision rather than an informal extension.

The requested timing is immediate for SEV 1 or one hour for confirmed customer-data impact. If the action cannot meet that timing safely, the owner records the available alternatives, the consequence of delay, and the person who accepts residual risk. Approval evidence is attached to the security incident timeline before execution unless an emergency path explicitly permits a retrospective record.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Recover and verify; detected through the stated suspected security event or confirmed compromise path                                             |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Review improve and retain Decision and approval rule

The decision for review improve and retain is made by Security incident commander and Legal Compliance lead. The approver checks whether the proposed action stays within the authority, threshold, and timing stated in this document. A decision that changes customer impact, data scope, financial exposure, or privileged access is treated as a new decision rather than an informal extension.

The requested timing is immediate for SEV 1 or one hour for confirmed customer-data impact. If the action cannot meet that timing safely, the owner records the available alternatives, the consequence of delay, and the person who accepts residual risk. Approval evidence is attached to the security incident timeline before execution unless an emergency path explicitly permits a retrospective record.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Review improve and retain; detected through the stated suspected security event or confirmed compromise path                                      |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Intake and severity Execution control

Execution of intake and severity uses security telemetry, preserved evidence store, incident workspace, and approved communication log. The operator or process owner performs only the approved scope, checks the stated preconditions, and records the time of each material action. The owner pauses work when a new dependency, higher information class, or broader customer effect appears.

For intake and severity, the completion output must be observable in the security incident timeline: a configured control, confirmed record, approved handoff, restored service, or documented decision. The owner validates that output against the original request and gives the affected people only confirmed information they need to act on.

## Contain while preserving evidence Execution control

Execution of contain while preserving evidence uses security telemetry, preserved evidence store, incident workspace, and approved communication log. The operator or process owner performs only the approved scope, checks the stated preconditions, and records the time of each material action. The owner pauses work when a new dependency, higher information class, or broader customer effect appears.

For contain while preserving evidence, the completion output must be observable in the security incident timeline: a configured control, confirmed record, approved handoff, restored service, or documented decision. The owner validates that output against the original request and gives the affected people only confirmed information they need to act on.

## Handle customer data events Execution control

Execution of handle customer data events uses security telemetry, preserved evidence store, incident workspace, and approved communication log. The operator or process owner performs only the approved scope, checks the stated preconditions, and records the time of each material action. The owner pauses work when a new dependency, higher information class, or broader customer effect appears.

For handle customer data events, the completion output must be observable in the security incident timeline: a configured control, confirmed record, approved handoff, restored service, or documented decision. The owner validates that output against the original request and gives the affected people only confirmed information they need to act on.

## Coordinate updates and decisions Execution control

Execution of coordinate updates and decisions uses security telemetry, preserved evidence store, incident workspace, and approved communication log. The operator or process owner performs only the approved scope, checks the stated preconditions, and records the time of each material action. The owner pauses work when a new dependency, higher information class, or broader customer effect appears.

For coordinate updates and decisions, the completion output must be observable in the security incident timeline: a configured control, confirmed record, approved handoff, restored service, or documented decision. The owner validates that output against the original request and gives the affected people only confirmed information they need to act on.

## Recover and verify Execution control

Execution of recover and verify uses security telemetry, preserved evidence store, incident workspace, and approved communication log. The operator or process owner performs only the approved scope, checks the stated preconditions, and records the time of each material action. The owner pauses work when a new dependency, higher information class, or broader customer effect appears.

For recover and verify, the completion output must be observable in the security incident timeline: a configured control, confirmed record, approved handoff, restored service, or documented decision. The owner validates that output against the original request and gives the affected people only confirmed information they need to act on.

## Review improve and retain Execution control

Execution of review improve and retain uses security telemetry, preserved evidence store, incident workspace, and approved communication log. The operator or process owner performs only the approved scope, checks the stated preconditions, and records the time of each material action. The owner pauses work when a new dependency, higher information class, or broader customer effect appears.

For review improve and retain, the completion output must be observable in the security incident timeline: a configured control, confirmed record, approved handoff, restored service, or documented decision. The owner validates that output against the original request and gives the affected people only confirmed information they need to act on.

## Intake and severity Exception and escalation handling

An exception is required when intake and severity would create or leave loss of evidence, ongoing compromise, or unapproved notification. The request describes the normal rule, why it cannot be met, the narrowest temporary scope, the compensating action, and the expiry. Urgency may change the order of documentation during a live event, but does not change the accountable approver.

The owner escalates to Security incident commander and Legal Compliance lead when the exception affects a customer, a restricted control, a legal commitment, or a cross-functional dependency. The exception is reviewed before expiry and the security incident timeline records whether the original control was restored or a further decision was approved.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Intake and severity; detected through the stated suspected security event or confirmed compromise path                                            |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Contain while preserving evidence Exception and escalation handling

An exception is required when contain while preserving evidence would create or leave loss of evidence, ongoing compromise, or unapproved notification. The request describes the normal rule, why it cannot be met, the narrowest temporary scope, the compensating action, and the expiry. Urgency may change the order of documentation during a live event, but does not change the accountable approver.

The owner escalates to Security incident commander and Legal Compliance lead when the exception affects a customer, a restricted control, a legal commitment, or a cross-functional dependency. The exception is reviewed before expiry and the security incident timeline records whether the original control was restored or a further decision was approved.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Contain while preserving evidence; detected through the stated suspected security event or confirmed compromise path                              |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Handle customer data events Exception and escalation handling

An exception is required when handle customer data events would create or leave loss of evidence, ongoing compromise, or unapproved notification. The request describes the normal rule, why it cannot be met, the narrowest temporary scope, the compensating action, and the expiry. Urgency may change the order of documentation during a live event, but does not change the accountable approver.

The owner escalates to Security incident commander and Legal Compliance lead when the exception affects a customer, a restricted control, a legal commitment, or a cross-functional dependency. The exception is reviewed before expiry and the security incident timeline records whether the original control was restored or a further decision was approved.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Handle customer data events; detected through the stated suspected security event or confirmed compromise path                                    |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Coordinate updates and decisions Exception and escalation handling

An exception is required when coordinate updates and decisions would create or leave loss of evidence, ongoing compromise, or unapproved notification. The request describes the normal rule, why it cannot be met, the narrowest temporary scope, the compensating action, and the expiry. Urgency may change the order of documentation during a live event, but does not change the accountable approver.

The owner escalates to Security incident commander and Legal Compliance lead when the exception affects a customer, a restricted control, a legal commitment, or a cross-functional dependency. The exception is reviewed before expiry and the security incident timeline records whether the original control was restored or a further decision was approved.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Coordinate updates and decisions; detected through the stated suspected security event or confirmed compromise path                               |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Recover and verify Exception and escalation handling

An exception is required when recover and verify would create or leave loss of evidence, ongoing compromise, or unapproved notification. The request describes the normal rule, why it cannot be met, the narrowest temporary scope, the compensating action, and the expiry. Urgency may change the order of documentation during a live event, but does not change the accountable approver.

The owner escalates to Security incident commander and Legal Compliance lead when the exception affects a customer, a restricted control, a legal commitment, or a cross-functional dependency. The exception is reviewed before expiry and the security incident timeline records whether the original control was restored or a further decision was approved.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Recover and verify; detected through the stated suspected security event or confirmed compromise path                                             |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Review improve and retain Exception and escalation handling

An exception is required when review improve and retain would create or leave loss of evidence, ongoing compromise, or unapproved notification. The request describes the normal rule, why it cannot be met, the narrowest temporary scope, the compensating action, and the expiry. Urgency may change the order of documentation during a live event, but does not change the accountable approver.

The owner escalates to Security incident commander and Legal Compliance lead when the exception affects a customer, a restricted control, a legal commitment, or a cross-functional dependency. The exception is reviewed before expiry and the security incident timeline records whether the original control was restored or a further decision was approved.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Review improve and retain; detected through the stated suspected security event or confirmed compromise path                                      |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Intake and severity Evidence and assurance

Assurance for intake and severity is based on evidence that another qualified reviewer can understand without attending the work. The evidence identifies request, owner, decision, actions, validation result, and unresolved follow-up. Screenshots or chat messages alone are insufficient if they do not show the underlying system state.

The relevant evidence is retained in the security incident timeline or its linked repository. The owner periodically samples completed work for missing approvals, expired temporary access, late actions, and mismatch between the stated outcome and the system of record. Material gaps are tracked to closure.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Intake and severity; detected through the stated suspected security event or confirmed compromise path                                            |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Contain while preserving evidence Evidence and assurance

Assurance for contain while preserving evidence is based on evidence that another qualified reviewer can understand without attending the work. The evidence identifies request, owner, decision, actions, validation result, and unresolved follow-up. Screenshots or chat messages alone are insufficient if they do not show the underlying system state.

The relevant evidence is retained in the security incident timeline or its linked repository. The owner periodically samples completed work for missing approvals, expired temporary access, late actions, and mismatch between the stated outcome and the system of record. Material gaps are tracked to closure.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Contain while preserving evidence; detected through the stated suspected security event or confirmed compromise path                              |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Handle customer data events Evidence and assurance

Assurance for handle customer data events is based on evidence that another qualified reviewer can understand without attending the work. The evidence identifies request, owner, decision, actions, validation result, and unresolved follow-up. Screenshots or chat messages alone are insufficient if they do not show the underlying system state.

The relevant evidence is retained in the security incident timeline or its linked repository. The owner periodically samples completed work for missing approvals, expired temporary access, late actions, and mismatch between the stated outcome and the system of record. Material gaps are tracked to closure.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Handle customer data events; detected through the stated suspected security event or confirmed compromise path                                    |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Coordinate updates and decisions Evidence and assurance

Assurance for coordinate updates and decisions is based on evidence that another qualified reviewer can understand without attending the work. The evidence identifies request, owner, decision, actions, validation result, and unresolved follow-up. Screenshots or chat messages alone are insufficient if they do not show the underlying system state.

The relevant evidence is retained in the security incident timeline or its linked repository. The owner periodically samples completed work for missing approvals, expired temporary access, late actions, and mismatch between the stated outcome and the system of record. Material gaps are tracked to closure.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Coordinate updates and decisions; detected through the stated suspected security event or confirmed compromise path                               |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Recover and verify Evidence and assurance

Assurance for recover and verify is based on evidence that another qualified reviewer can understand without attending the work. The evidence identifies request, owner, decision, actions, validation result, and unresolved follow-up. Screenshots or chat messages alone are insufficient if they do not show the underlying system state.

The relevant evidence is retained in the security incident timeline or its linked repository. The owner periodically samples completed work for missing approvals, expired temporary access, late actions, and mismatch between the stated outcome and the system of record. Material gaps are tracked to closure.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Recover and verify; detected through the stated suspected security event or confirmed compromise path                                             |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Review improve and retain Evidence and assurance

Assurance for review improve and retain is based on evidence that another qualified reviewer can understand without attending the work. The evidence identifies request, owner, decision, actions, validation result, and unresolved follow-up. Screenshots or chat messages alone are insufficient if they do not show the underlying system state.

The relevant evidence is retained in the security incident timeline or its linked repository. The owner periodically samples completed work for missing approvals, expired temporary access, late actions, and mismatch between the stated outcome and the system of record. Material gaps are tracked to closure.

| **Operational field**  | **Required detail**                                                                                                                               |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trigger                | Review improve and retain; detected through the stated suspected security event or confirmed compromise path                                      |
| Owner                  | Security incident commander and Legal Compliance lead                                                                                             |
| Required record        | security incident timeline                                                                                                                        |
| Decision or escalation | immediate for SEV 1 or one hour for confirmed customer-data impact; escalate for loss of evidence, ongoing compromise, or unapproved notification |

## Intake and severity Edge case and recovery path

An edge case in intake and severity occurs when the normal flow cannot safely resolve the suspected security event or confirmed compromise. Typical signals include loss of evidence, ongoing compromise, or unapproved notification. The assigned owner stabilizes the situation within their approved authority, preserves the minimum relevant record, and requests specialist input before making an irreversible change.

Recovery is complete only when the owner confirms the affected process or control is operating again, tells dependent teams what changed, and assigns any residual action. The recovery decision and lessons are linked to the security incident timeline so the next occurrence can use a better-known path.

## Contain while preserving evidence Edge case and recovery path

An edge case in contain while preserving evidence occurs when the normal flow cannot safely resolve the suspected security event or confirmed compromise. Typical signals include loss of evidence, ongoing compromise, or unapproved notification. The assigned owner stabilizes the situation within their approved authority, preserves the minimum relevant record, and requests specialist input before making an irreversible change.

Recovery is complete only when the owner confirms the affected process or control is operating again, tells dependent teams what changed, and assigns any residual action. The recovery decision and lessons are linked to the security incident timeline so the next occurrence can use a better-known path.

## Handle customer data events Edge case and recovery path

An edge case in handle customer data events occurs when the normal flow cannot safely resolve the suspected security event or confirmed compromise. Typical signals include loss of evidence, ongoing compromise, or unapproved notification. The assigned owner stabilizes the situation within their approved authority, preserves the minimum relevant record, and requests specialist input before making an irreversible change.

Recovery is complete only when the owner confirms the affected process or control is operating again, tells dependent teams what changed, and assigns any residual action. The recovery decision and lessons are linked to the security incident timeline so the next occurrence can use a better-known path.

## Coordinate updates and decisions Edge case and recovery path

An edge case in coordinate updates and decisions occurs when the normal flow cannot safely resolve the suspected security event or confirmed compromise. Typical signals include loss of evidence, ongoing compromise, or unapproved notification. The assigned owner stabilizes the situation within their approved authority, preserves the minimum relevant record, and requests specialist input before making an irreversible change.

Recovery is complete only when the owner confirms the affected process or control is operating again, tells dependent teams what changed, and assigns any residual action. The recovery decision and lessons are linked to the security incident timeline so the next occurrence can use a better-known path.

## Recover and verify Edge case and recovery path

An edge case in recover and verify occurs when the normal flow cannot safely resolve the suspected security event or confirmed compromise. Typical signals include loss of evidence, ongoing compromise, or unapproved notification. The assigned owner stabilizes the situation within their approved authority, preserves the minimum relevant record, and requests specialist input before making an irreversible change.

Recovery is complete only when the owner confirms the affected process or control is operating again, tells dependent teams what changed, and assigns any residual action. The recovery decision and lessons are linked to the security incident timeline so the next occurrence can use a better-known path.

## Review improve and retain Edge case and recovery path

An edge case in review improve and retain occurs when the normal flow cannot safely resolve the suspected security event or confirmed compromise. Typical signals include loss of evidence, ongoing compromise, or unapproved notification. The assigned owner stabilizes the situation within their approved authority, preserves the minimum relevant record, and requests specialist input before making an irreversible change.

Recovery is complete only when the owner confirms the affected process or control is operating again, tells dependent teams what changed, and assigns any residual action. The recovery decision and lessons are linked to the security incident timeline so the next occurrence can use a better-known path.

## Intake and severity Dependencies and handoff

Intake and severity depends on a complete handoff between security telemetry, preserved evidence store, incident workspace, and approved communication log. Before work moves to another role or team, the current owner identifies the receiving owner, the state being transferred, open constraints, and the decision that remains pending. A handoff is incomplete if the receiver must reconstruct critical context from scattered messages.

The receiving owner confirms acceptance in the security incident timeline and checks whether their own approval or control is required. If a dependency cannot meet its agreed timing of immediate for SEV 1 or one hour for confirmed customer-data impact, the issue is raised to Security incident commander and Legal Compliance lead with an impact statement and a viable alternative path.

## Contain while preserving evidence Dependencies and handoff

Contain while preserving evidence depends on a complete handoff between security telemetry, preserved evidence store, incident workspace, and approved communication log. Before work moves to another role or team, the current owner identifies the receiving owner, the state being transferred, open constraints, and the decision that remains pending. A handoff is incomplete if the receiver must reconstruct critical context from scattered messages.

The receiving owner confirms acceptance in the security incident timeline and checks whether their own approval or control is required. If a dependency cannot meet its agreed timing of immediate for SEV 1 or one hour for confirmed customer-data impact, the issue is raised to Security incident commander and Legal Compliance lead with an impact statement and a viable alternative path.

## Handle customer data events Dependencies and handoff

Handle customer data events depends on a complete handoff between security telemetry, preserved evidence store, incident workspace, and approved communication log. Before work moves to another role or team, the current owner identifies the receiving owner, the state being transferred, open constraints, and the decision that remains pending. A handoff is incomplete if the receiver must reconstruct critical context from scattered messages.

The receiving owner confirms acceptance in the security incident timeline and checks whether their own approval or control is required. If a dependency cannot meet its agreed timing of immediate for SEV 1 or one hour for confirmed customer-data impact, the issue is raised to Security incident commander and Legal Compliance lead with an impact statement and a viable alternative path.

## Coordinate updates and decisions Dependencies and handoff

Coordinate updates and decisions depends on a complete handoff between security telemetry, preserved evidence store, incident workspace, and approved communication log. Before work moves to another role or team, the current owner identifies the receiving owner, the state being transferred, open constraints, and the decision that remains pending. A handoff is incomplete if the receiver must reconstruct critical context from scattered messages.

The receiving owner confirms acceptance in the security incident timeline and checks whether their own approval or control is required. If a dependency cannot meet its agreed timing of immediate for SEV 1 or one hour for confirmed customer-data impact, the issue is raised to Security incident commander and Legal Compliance lead with an impact statement and a viable alternative path.

## Recover and verify Dependencies and handoff

Recover and verify depends on a complete handoff between security telemetry, preserved evidence store, incident workspace, and approved communication log. Before work moves to another role or team, the current owner identifies the receiving owner, the state being transferred, open constraints, and the decision that remains pending. A handoff is incomplete if the receiver must reconstruct critical context from scattered messages.

The receiving owner confirms acceptance in the security incident timeline and checks whether their own approval or control is required. If a dependency cannot meet its agreed timing of immediate for SEV 1 or one hour for confirmed customer-data impact, the issue is raised to Security incident commander and Legal Compliance lead with an impact statement and a viable alternative path.

## Review improve and retain Dependencies and handoff

Review improve and retain depends on a complete handoff between security telemetry, preserved evidence store, incident workspace, and approved communication log. Before work moves to another role or team, the current owner identifies the receiving owner, the state being transferred, open constraints, and the decision that remains pending. A handoff is incomplete if the receiver must reconstruct critical context from scattered messages.

The receiving owner confirms acceptance in the security incident timeline and checks whether their own approval or control is required. If a dependency cannot meet its agreed timing of immediate for SEV 1 or one hour for confirmed customer-data impact, the issue is raised to Security incident commander and Legal Compliance lead with an impact statement and a viable alternative path.

## Intake and severity Control testing and review

Control testing for intake and severity checks that the process works in the actual system, not only that a written instruction exists. The tester selects completed cases, traces the decision through security telemetry, preserved evidence store, incident workspace, and approved communication log, and checks that the recorded outcome matches the stated rule and authority.

The test records sample period, selection method, expected result, actual result, and remediation owner in the security incident timeline. A gap that could create loss of evidence, ongoing compromise, or unapproved notification is corrected promptly and is not deferred solely because the written policy is clear.

## Contain while preserving evidence Control testing and review

Control testing for contain while preserving evidence checks that the process works in the actual system, not only that a written instruction exists. The tester selects completed cases, traces the decision through security telemetry, preserved evidence store, incident workspace, and approved communication log, and checks that the recorded outcome matches the stated rule and authority.

The test records sample period, selection method, expected result, actual result, and remediation owner in the security incident timeline. A gap that could create loss of evidence, ongoing compromise, or unapproved notification is corrected promptly and is not deferred solely because the written policy is clear.

## Handle customer data events Control testing and review

Control testing for handle customer data events checks that the process works in the actual system, not only that a written instruction exists. The tester selects completed cases, traces the decision through security telemetry, preserved evidence store, incident workspace, and approved communication log, and checks that the recorded outcome matches the stated rule and authority.

The test records sample period, selection method, expected result, actual result, and remediation owner in the security incident timeline. A gap that could create loss of evidence, ongoing compromise, or unapproved notification is corrected promptly and is not deferred solely because the written policy is clear.

## Coordinate updates and decisions Control testing and review

Control testing for coordinate updates and decisions checks that the process works in the actual system, not only that a written instruction exists. The tester selects completed cases, traces the decision through security telemetry, preserved evidence store, incident workspace, and approved communication log, and checks that the recorded outcome matches the stated rule and authority.

The test records sample period, selection method, expected result, actual result, and remediation owner in the security incident timeline. A gap that could create loss of evidence, ongoing compromise, or unapproved notification is corrected promptly and is not deferred solely because the written policy is clear.

## Recover and verify Control testing and review

Control testing for recover and verify checks that the process works in the actual system, not only that a written instruction exists. The tester selects completed cases, traces the decision through security telemetry, preserved evidence store, incident workspace, and approved communication log, and checks that the recorded outcome matches the stated rule and authority.

The test records sample period, selection method, expected result, actual result, and remediation owner in the security incident timeline. A gap that could create loss of evidence, ongoing compromise, or unapproved notification is corrected promptly and is not deferred solely because the written policy is clear.

## Review improve and retain Control testing and review

Control testing for review improve and retain checks that the process works in the actual system, not only that a written instruction exists. The tester selects completed cases, traces the decision through security telemetry, preserved evidence store, incident workspace, and approved communication log, and checks that the recorded outcome matches the stated rule and authority.

The test records sample period, selection method, expected result, actual result, and remediation owner in the security incident timeline. A gap that could create loss of evidence, ongoing compromise, or unapproved notification is corrected promptly and is not deferred solely because the written policy is clear.

## Intake and severity Segregation of duties

For intake and severity, no person should initiate, approve, execute, and validate a material action when separation is practical. The workflow assigns distinct review points to Security incident commander and Legal Compliance lead; access through security telemetry, preserved evidence store, incident workspace, and approved communication log should reflect the same division of responsibility.

Where a small team cannot separate every task, the owner documents an independent retrospective review in the security incident timeline. The review checks the action against the original scope, evidence, and risk condition rather than merely confirming that work occurred.

## Contain while preserving evidence Segregation of duties

For contain while preserving evidence, no person should initiate, approve, execute, and validate a material action when separation is practical. The workflow assigns distinct review points to Security incident commander and Legal Compliance lead; access through security telemetry, preserved evidence store, incident workspace, and approved communication log should reflect the same division of responsibility.

Where a small team cannot separate every task, the owner documents an independent retrospective review in the security incident timeline. The review checks the action against the original scope, evidence, and risk condition rather than merely confirming that work occurred.

## Handle customer data events Segregation of duties

For handle customer data events, no person should initiate, approve, execute, and validate a material action when separation is practical. The workflow assigns distinct review points to Security incident commander and Legal Compliance lead; access through security telemetry, preserved evidence store, incident workspace, and approved communication log should reflect the same division of responsibility.

Where a small team cannot separate every task, the owner documents an independent retrospective review in the security incident timeline. The review checks the action against the original scope, evidence, and risk condition rather than merely confirming that work occurred.

## Coordinate updates and decisions Segregation of duties

For coordinate updates and decisions, no person should initiate, approve, execute, and validate a material action when separation is practical. The workflow assigns distinct review points to Security incident commander and Legal Compliance lead; access through security telemetry, preserved evidence store, incident workspace, and approved communication log should reflect the same division of responsibility.

Where a small team cannot separate every task, the owner documents an independent retrospective review in the security incident timeline. The review checks the action against the original scope, evidence, and risk condition rather than merely confirming that work occurred.

## Recover and verify Segregation of duties

For recover and verify, no person should initiate, approve, execute, and validate a material action when separation is practical. The workflow assigns distinct review points to Security incident commander and Legal Compliance lead; access through security telemetry, preserved evidence store, incident workspace, and approved communication log should reflect the same division of responsibility.

Where a small team cannot separate every task, the owner documents an independent retrospective review in the security incident timeline. The review checks the action against the original scope, evidence, and risk condition rather than merely confirming that work occurred.

## Review improve and retain Segregation of duties

For review improve and retain, no person should initiate, approve, execute, and validate a material action when separation is practical. The workflow assigns distinct review points to Security incident commander and Legal Compliance lead; access through security telemetry, preserved evidence store, incident workspace, and approved communication log should reflect the same division of responsibility.

Where a small team cannot separate every task, the owner documents an independent retrospective review in the security incident timeline. The review checks the action against the original scope, evidence, and risk condition rather than merely confirming that work occurred.

## Intake and severity Communication protocol

Communication about intake and severity is directed to the people who must decide, act, or be affected. The owner states confirmed facts, current action, customer or business impact where relevant, and the next update time. Technical speculation, credentials, and unnecessary personal or customer information are excluded from the update.

If the matter could create loss of evidence, ongoing compromise, or unapproved notification, the owner asks Security incident commander and Legal Compliance lead to approve the audience and content before an external or broad internal message is sent. The final communication reference is attached to the security incident timeline so later reviewers can reconcile what was said with the actual decision.

## Contain while preserving evidence Communication protocol

Communication about contain while preserving evidence is directed to the people who must decide, act, or be affected. The owner states confirmed facts, current action, customer or business impact where relevant, and the next update time. Technical speculation, credentials, and unnecessary personal or customer information are excluded from the update.

If the matter could create loss of evidence, ongoing compromise, or unapproved notification, the owner asks Security incident commander and Legal Compliance lead to approve the audience and content before an external or broad internal message is sent. The final communication reference is attached to the security incident timeline so later reviewers can reconcile what was said with the actual decision.

## Handle customer data events Communication protocol

Communication about handle customer data events is directed to the people who must decide, act, or be affected. The owner states confirmed facts, current action, customer or business impact where relevant, and the next update time. Technical speculation, credentials, and unnecessary personal or customer information are excluded from the update.

If the matter could create loss of evidence, ongoing compromise, or unapproved notification, the owner asks Security incident commander and Legal Compliance lead to approve the audience and content before an external or broad internal message is sent. The final communication reference is attached to the security incident timeline so later reviewers can reconcile what was said with the actual decision.

## Coordinate updates and decisions Communication protocol

Communication about coordinate updates and decisions is directed to the people who must decide, act, or be affected. The owner states confirmed facts, current action, customer or business impact where relevant, and the next update time. Technical speculation, credentials, and unnecessary personal or customer information are excluded from the update.

If the matter could create loss of evidence, ongoing compromise, or unapproved notification, the owner asks Security incident commander and Legal Compliance lead to approve the audience and content before an external or broad internal message is sent. The final communication reference is attached to the security incident timeline so later reviewers can reconcile what was said with the actual decision.

## Recover and verify Communication protocol

Communication about recover and verify is directed to the people who must decide, act, or be affected. The owner states confirmed facts, current action, customer or business impact where relevant, and the next update time. Technical speculation, credentials, and unnecessary personal or customer information are excluded from the update.

If the matter could create loss of evidence, ongoing compromise, or unapproved notification, the owner asks Security incident commander and Legal Compliance lead to approve the audience and content before an external or broad internal message is sent. The final communication reference is attached to the security incident timeline so later reviewers can reconcile what was said with the actual decision.

## Review improve and retain Communication protocol

Communication about review improve and retain is directed to the people who must decide, act, or be affected. The owner states confirmed facts, current action, customer or business impact where relevant, and the next update time. Technical speculation, credentials, and unnecessary personal or customer information are excluded from the update.

If the matter could create loss of evidence, ongoing compromise, or unapproved notification, the owner asks Security incident commander and Legal Compliance lead to approve the audience and content before an external or broad internal message is sent. The final communication reference is attached to the security incident timeline so later reviewers can reconcile what was said with the actual decision.