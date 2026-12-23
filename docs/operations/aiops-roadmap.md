# AIOps Roadmap

## Scope

AIOps is advisory only. It must not change infrastructure or execute recovery without human approval.

## Proposed Local Improvements

- Summarize Prometheus alert payloads.
- Draft incident reports from logs and metric snapshots.
- Suggest likely investigation queries.
- Identify repeated alert patterns.
- Create a human-reviewed runbook summary.

## Data Boundaries

- Do not send credentials or private keys to external AI services.
- Send only approved, anonymized operational summaries.
- Keep model outputs advisory.
- Require human approval for recovery or infrastructure changes.

## Implementation Status

No AI API or paid dependency is implemented. Azure deployment and data-retention decisions remain pending.
