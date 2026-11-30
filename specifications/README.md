# AION Specifications

**Status: Proposed specifications; not implementation contracts until reviewed and accepted.**

The detailed domain specifications are maintained as canonical documents under
[`docs/03-engine-domains/`](../docs/03-engine-domains/README.md) to keep architecture
context alongside component contracts.

| Specification | Canonical document | Core review criteria |
| --- | --- | --- |
| Engine | [AION Core](../docs/03-engine-domains/core/specification.md) | Composition, capability discovery, context, lifecycle, errors, extension and authorization |
| Inference | [AION Inference](../docs/03-engine-domains/inference/specification.md) | Model metadata, adapter capabilities, bounded execution, streaming/batch, error normalization |
| Compute | [AION Compute](../docs/03-engine-domains/compute/specification.md) | Resource disclosure, quota, allocation/release, isolation, device failure |
| Runtime | [AION Runtime](../docs/03-engine-domains/runtime/specification.md) | State machine, deadline, cancellation, resource lifecycle, isolation and observability |
| Interfaces | [Interface conventions](../docs/05-interfaces/README.md) | Authentication, authorization, schemas, idempotency, compatibility, retries |
| Integration | [AION–AETHER contract](../docs/06-integration/aether-integration.md) | Trust establishment, ownership, data boundary, events, telemetry, error behavior |

Accept a specification only after an accountable owner, compatibility scope, security
review, and testable acceptance criteria are recorded. The schemas in `schemas/` are
illustrative drafts, not automatically accepted specifications.

