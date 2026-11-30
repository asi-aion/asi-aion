# Validation Tests

The current automated check is documentation-only. Install its pinned schema
validation dependency and run:

```sh
python3 -m pip install -r tests/documentation/requirements.txt
python3 tests/documentation/validate.py
```

It validates relative Markdown links and image references, fenced code blocks,
Mermaid block declarations, JSON syntax, JSON Schema structure, the illustrative
workload example, required repository paths, and common credential patterns. It does
not render Markdown, fully parse Mermaid, call services, or prove any AION capability
is implemented.

