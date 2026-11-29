# Validation evidence

The adopted v0.1.0 release contains a reproducible Python validator and a recorded validation report.

## Recorded results

| Check | Result |
|---|---:|
| JSON Schema Draft 2020-12 schema meta-checks | 7/7 passed |
| Synthetic example records | 7/7 passed |
| Structural negative cases | 11/11 rejected |
| Semantic negative cases | 7/7 rejected |
| Total negative cases | 18/18 rejected |
| Source-file blob integrity at validation time | 15/15 matched |

The formal run was recorded on 2026-11-22 using Python `jsonschema 4.26.0`. Before adoption, the canonical schemas were compared against the tested draft package: all seven schemas retained identical validation rules after normalizing only their versioned `$id` values, and the seven examples, fixture, and requirements file were byte-identical.

## Reproduce

From the `projects/ag-s/` directory:

```bash
python -m pip install -r contracts/v0.1.0/requirements.txt
python contracts/v0.1.0/validate_contracts.py
```

## Limitations

- These are recorded contract-validation results, not proof of production deployment or ecosystem adoption.
- The validator does not resolve every evidence reference against a live canonical registry.
- It cannot determine whether a cited artifact genuinely proves a claim; human review is still required.
- External artifact URIs are not downloaded or hashed by the offline validator.
- A passing schema check does not establish that an AI host enforces its documented permissions.

Re-run the validator after copying or changing the public snapshot before relying on it as a fresh verification result.
