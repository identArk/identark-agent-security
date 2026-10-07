# IdentArk Agent Security

Integration guidance and offline approval-evidence checks for developers
building AI agents. Installing this skills plugin does not automatically
protect an agent or connect this chat to an IdentArk account.

## Workflows

- **Protect agent:** explain the credential boundary and prepare a minimal
  Python or TypeScript gateway integration. Existing account holders can
  follow IdentArk's own browser quickstart to validate a real inference call.
- **Verify approval evidence:** check a selected non-secret export offline,
  or show a real verifier accepting a synthetic chain and rejecting altered
  or reordered records. Requires Python 3.11+ and a compatible public CLI;
  the pinned setup is in the skill reference. PyPI CLI 0.1.0 is insufficient.

Starter requests:

> Show me how to move my Python agent to IdentArk Gateway Mode.
>
> Demonstrate how changing an approval record breaks evidence verification.
>
> Explain what a passing IdentArk evidence check does and does not prove.

The demo runs offline after dependency installation. In chat-only surfaces
without an execution tool, the evidence skill provides the local command and
states that it has not executed verification.

## Data handling

This version has no MCP connection, account login, telemetry, background hooks,
or payment flow. The helper has no network calls and prints only a bounded
verification summary. Keep customer evidence local; do not upload secrets or
raw logs into a conversation. The host AI product processes the conversation
and any files the human shares under that host's own data controls. Installing
dependencies contacts their public distribution services. Following a link to
IdentArk's website is a separate interaction governed by its privacy notice.

Evidence checks establish consistency of supplied records. They do not prove
server origin, complete history, policy enforcement, or that a tool executed.
The synthetic demo is not a live human-approval demonstration.

## Support

Documentation: https://docs.identark.io

Website: https://identark.io

Public support contact: hello@identark.io. Send redacted summaries, never keys,
tokens, raw customer evidence, or credential-bearing logs.

License: MIT; see LICENSE. This package contains public-facing workflows only.
