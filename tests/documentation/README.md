# Documentation Validation

Install the pinned dependency and run the validator at the repository root:

```sh
python3 -m pip install -r tests/documentation/requirements.txt
python3 tests/documentation/validate.py
```

The validator performs local static checks only. A successful result means those
checks passed for the files on disk; it is not an architecture approval or production
validation.

