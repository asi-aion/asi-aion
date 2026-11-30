# Contributing

Thank you for helping improve the ARYBIT AION architecture and documentation.
This repository is currently a profile and documentation repository; contributions
must not imply that proposed designs are implemented.

## Before proposing a change

1. Read the [documentation index](docs/README.md) and [development status](docs/01-foundation/development-status.md).
2. Search existing specifications and [architectural decision records](docs/02-architecture/architectural-decisions/README.md) before introducing a new concept.
3. For an unresolved architectural choice, submit a proposal or ADR rather than describing it as approved.
4. Do not include credentials, private data, unlicensed assets, or sensitive infrastructure details.

## Documentation changes

- State each capability's status: Proposed, Specified, In development, Implemented, Tested, Production validated, or Deprecated.
- Prefer precise, testable statements and distinguish normative contracts from examples.
- Mark example requests, schemas, and diagrams as illustrative until implementation and validation exist.
- Link related documents with relative paths and update the documentation index when adding a significant document.
- Preserve the AION/AETHER responsibility boundary and existing brand assets.
- Install the pinned documentation-validation dependency with
  `python3 -m pip install -r tests/documentation/requirements.txt`, then run
  `python3 tests/documentation/validate.py` before submitting.

## Pull requests

Keep changes focused. Explain the problem, documents affected, architectural consequences,
validation performed, and any decision that still needs approval. Do not claim that a
design is implemented merely because its documentation or schema exists.

There is currently no implementation-language or runtime requirement for this repository.
Future source contributions must first establish language-specific standards with the
relevant implementation specification.
