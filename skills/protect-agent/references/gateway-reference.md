# Gateway integration reference

The core SDK package is `identark` on both PyPI and npm. Python requires 3.10+
and the TypeScript SDK uses native fetch. Both have zero required runtime
dependencies. Provider libraries for local development are optional.

## Minimal production shape

These are integration examples, not commands to execute automatically. An
existing session and scoped runtime authentication must be configured outside
the conversation. Do not inspect or print their values.

Python:

```python
from identark import ControlPlaneGateway, Message, Role

gateway = ControlPlaneGateway()

async def greet():
    return await gateway.invoke_llm(
        new_messages=[Message(role=Role.USER, content="Hello, IdentArk!")]
    )
```

TypeScript:

```typescript
import { ControlPlaneGateway, Role } from "identark";

const gateway = new ControlPlaneGateway();

export async function greet() {
  return gateway.invokeLlm([
    { role: Role.USER, content: "Hello, IdentArk!" },
  ]);
}
```

The runtime supplies `IDENTARK_SESSION_TOKEN` or `IDENTARK_API_KEY`,
`IDENTARK_CONTROL_PLANE_URL`, and a session ID when needed. These are names,
not permission to inspect values. Restrict runtime tokens to the registered
agent, required scopes, and a short lifetime. Provider credentials remain in
the control plane; local host isolation depends on the deployment.

`invoke_llm` / `invokeLlm` routes inference. A returned tool call must be
authorized and executed separately through an appropriate governed tool path.
Do not execute a tool directly and describe it as protected by the LLM gateway.

## First recorded request with an existing account

Human-facing walkthrough: https://identark.io/dashboard/quickstart

1. The human signs in with an invited account and configures a provider
   credential in IdentArk's account interface, outside the plugin.
2. The walkthrough runs a fixed greeting in a bounded session. It may incur
   provider charges. Setup is not proof of a successful provider call.
3. The separate zero-budget check succeeds only when the server returns HTTP
   402 with `cost_cap_exceeded`. Other 402s, 401/403, timeouts, and network
   failures do not establish budget enforcement.
4. The human inspects matching session-specific server audit records.

The quickstart currently covers OpenAI inference. It does not demonstrate
business-tool execution or human approval. The budget check happens before
execution; the session budget is not a guaranteed exact maximum next-call
charge. Its downloaded receipt is unsigned and is not an approval-evidence
bundle accepted by the verifier.

## Useful support links

- Python SDK: https://github.com/identArk/identark
- TypeScript SDK: https://github.com/identArk/identark-js
- CLI: https://github.com/identArk/identark-cli
- Documentation: https://docs.identark.io
- Trust-proof explanation: https://identark.io/trust-proof

Confirm the installed SDK's interface before adapting more advanced methods.
Keep the user's provider choice; do not change models to make an example work.
