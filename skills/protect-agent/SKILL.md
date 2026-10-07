---
name: protect-agent
description: Plan an IdentArk gateway integration for a Python or TypeScript AI agent, explain its credential boundary, and guide an existing account to a first governed request.
---

Help the developer move provider credentials out of the agent process while
preserving their existing agent logic. This skill provides integration guidance;
it does not connect this chat to an IdentArk workspace or enforce policy itself.

Use [gateway-reference.md](references/gateway-reference.md) for the supported
SDK patterns and first-run workflow. Choose the user's language. If unspecified,
infer it from a non-sensitive project description or ask once.

1. Establish whether provider calls run in the local host process or through
   IdentArk's control plane. Work from descriptions and redacted snippets;
   do not read credential files, environment dumps, keychains, or authentication
   settings. Do not solicit, handle, or echo API keys, passwords, OTPs, or tokens.
2. Show the smallest gateway change. Explain that a scoped IdentArk
   authentication token still exists: provider-credential isolation is not the
   absence of all credentials. `DirectGateway` retains the provider credential
   in its host process. Generated code must not contain a credential value.
3. For an existing IdentArk account, direct the human to the browser quickstart
   in the reference. The human configures credentials in IdentArk's own account
   interface outside this plugin. Do not automate credential entry, login, or
   workspace mutations through this skills-only plugin.
4. Explain how to distinguish a successful governed request, a confirmed budget
   denial, and an unrelated failure. Never turn a simulated run, setup metadata,
   or an unsigned receipt into evidence of a real protected call.

Return a practical integration snippet, the credential boundary it establishes,
and the next validation step. Do not promise that installing this plugin protects
all tools, requests, or host processes. Tool calls need their own governed
execution path; provider inference through the SDK does not authorize tools.

The plugin does not sell subscriptions or promote upgrades. Keep any link
relevant to the user's requested integration or troubleshooting task.
