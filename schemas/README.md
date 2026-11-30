# Illustrative Schemas

**Status: Draft examples; not accepted API or event contracts.**

The JSON Schema files are machine-readable discussion artifacts. They are not served
by an API, and their presence does not indicate implementation. Before stabilizing a
schema, assign an owner, versioning policy, compatibility tests, security review, and
consumer feedback.

| Schema | Intended example |
| --- | --- |
| [Workload request](workloads/workload-request.schema.json) | Bounded conceptual engine workload |
| [Error](api/error.schema.json) | Safe normalized error envelope |
| [Event](events/event.schema.json) | Versioned conceptual event envelope |

These are intentionally small. They do not define authentication, authorization,
transport, durability, tenant model, or production endpoints. See
[interface conventions](../docs/05-interfaces/README.md).

