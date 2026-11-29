# Contributing

AG-S is an early-stage project. Contributions that improve clarity, testability, interoperability, or security are welcome for review.

## Before opening a pull request

1. Open an issue describing the problem and proposed change.
2. Keep changes scoped and explain which contract, document, or behavior is affected.
3. Do not include secrets, access tokens, personal data, private chat transcripts, or production project data.
4. For contract changes, preserve released versions and propose a new versioned directory rather than editing an adopted release in place.

## Validate the shared-record contract

From this directory, install the pinned dependency and run:

```bash
python -m pip install -r contracts/v0.1.0/requirements.txt
python contracts/v0.1.0/validate_contracts.py
```

Include the command output and explain any limitations. A passing validator does not replace review of whether evidence genuinely supports a claim or whether references resolve to authoritative records.

All contributions remain subject to review. A pull request is not accepted or deployed merely because an automated agent or check reports success.
