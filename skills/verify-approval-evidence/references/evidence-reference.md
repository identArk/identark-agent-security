# Approval evidence reference

## Dependencies and release status

The helper requires Python 3.11+ and the public IdentArk CLI's
`identark_cli.core.audit_evidence` module. The PyPI `identark-cli==0.1.0`
distribution inspected on 7 October 2026 lacks that module. Do not claim that
installing that release enables this workflow.

For review, the compatible public CLI commit is pinned:

```sh
python3 -m venv .venv-identark-evidence
.venv-identark-evidence/bin/python -m pip install "identark-cli @ https://github.com/identArk/identark-cli/archive/10dec9b9dabd37c205f22c5acb8760bbafbe28cb.tar.gz"
```

These setup commands download the CLI and its declared dependencies. Run them
only in an environment where software installation is authorized. Subsequent
verification and the synthetic demo run offline. No verifier or backend code
is vendored into this plugin. Once a compatible CLI is published to PyPI,
update this prerequisite and retest before releasing a new plugin version.

From this skill's directory, using the interpreter where the CLI was installed:

```sh
python scripts/evidence_check.py demo
python scripts/evidence_check.py verify /path/to/selected-approval-evidence.json
```

Exit codes: 0 = demo expectations met or supplied evidence valid;
1 = evidence invalid or unreadable; 2 = dependency/usage unavailable.
The helper prints only fixed-schema JSON summaries. Input is limited to 4 MiB.

## Supported exports

- V1: `identark.approval-chain.evidence/v1`
- V2: `identark.approval-decision.evidence/v2`
- Algorithm: SHA-256
- Canonicalization: `python-json-sort-keys-v1`

An authenticated human exports in their own trusted terminal outside this
plugin, where a compatible CLI is installed:

```sh
identark audit export --output identark-approval-evidence.json
identark audit export --format v2 --output identark-decision-evidence.json
```

These are different from the quickstart's unsigned inference receipt and local
development activity files. The helper never exports evidence or accesses an
account. Portable exports exclude raw tool arguments, prompts, model output,
credentials, and capability tokens. Human/organisation references can still
be personal or customer data; use synthetic fixtures for public demos.

## Meaning of a passing result

The verifier recomputes payload hashes and walks predecessor links in supplied
order. Modifying a hashed field or reordering the chain without rebuilding it
is detectable. A person able to recreate all records can recreate a consistent
chain. Truncation plus a changed declared head may also pass. A signed or
externally anchored checkpoint is needed for stronger claims about origin or
completeness. V2 verification does not independently validate its linked v1
records or establish that a policy was actually enforced.
