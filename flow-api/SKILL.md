---
name: flow-api
description: "Extract code- and test-backed HTTP contracts for completed backend work owned by a direct Plan or Todo, especially without generated API docs. The main session confirms scope; a contract-writer extracts it."
---

# Flow API

Follow the target project's interaction and artifact languages from [language policy](../_agents/language-policy.md); pass both to delegates.

Extract a contract fragment from completed backend work for frontend-agent integration. The main session confirms scope; a contract-writer extracts it.

## When to use

- Backend work in a direct Plan or Todo is finishing, usually within `/flow-do`.
- It adds or changes externally exposed HTTP endpoints.
- A frontend agent needs the contract for integration.

## Core disciplines

1. **One execution owner, one fragment.** Cover only the completed direct Plan/Todo's endpoints; no fabricated Todo or whole-API extraction.
2. **Write for agents.** Prefer precise structure over narrative presentation.
3. **Derive from code/tests**, not memory or invention.
4. **Regenerate when interfaces change.**

## Workflow

### Step 1: Confirm endpoint scope

Read the actual owner's criteria and list only its added/changed endpoints. A direct Plan reference is sufficient. Example:

```
本待办涉及的端点：
- POST /posts/:id/comments（新增）
- GET /posts/:id/comments（新增）
```

Exclude unrelated endpoints.

### Step 2: Extract the contract

Read `docs/agents/execution-mode.md`. If missing/invalid rather than subagent/inline, default to subagent and advise checking configuration; respect a task-specific override.

Use the selected model under the [shared model rules](../_agents/workflow-contract.md#基础模型); inline execution keeps the main-session model.

In subagent mode, pass the actual direct Plan or Todo reference, completed endpoint scope/criteria, feature and output slugs, and route/validation/test locations.

Derive in order: **tests → routes → types/validation → error handling**. Preserve Todo paths `contracts/<ticket-slug>.md`; direct Plans use `contracts/plan-<plan-slug>.md`. Use one file per actual owner and one block per endpoint. Every field must trace to code/tests; missing evidence is reported, not invented.

In inline mode or an explicit override, follow `_agents/contract-writer.prompt.md` directly for extraction and block format. That role prompt is the sole execution source in both modes.

Contracts follow the same tracker as Specs/tickets. Local mode uses `.scratch/<feature-slug>/contracts/`; for a remote tracker, attach to the issue or use its declared contract-storage convention.

### Step 3: Review the fragment

Before writing or attaching a fragment, verify the owner's endpoints, error codes, required fields, sanitized examples and per-case evidence under the [contract-writer rules](../_agents/contract-writer.prompt.md). Preserve the actual Plan or Todo reference. Test source alone cannot justify a passing result. Report missing coverage to the supervisor.

### Step 4: Regenerate after changes

If paths, fields, or error codes change, regenerate affected owner fragments, update the generation date, and add `**变更说明**: <what changed>`.

If frontend integration finds a response/contract mismatch, report that the contract may be stale and regenerate the affected fragment.

## Output

The owner's real local fragment or declared remote equivalent, covering only its completed endpoints. Direct Plan contracts do not imply whole-Plan engineering completion or user acceptance.

## Boundaries

| Appropriate | Inappropriate |
|-------------|---------------|
| Projects without generated API docs, such as Node.js backends | OpenAPI/tRPC/GraphQL sources that can export their contract directly |
| Just-completed backend work | Reconstructing old work without rereading/verifying source |
| Frontend/backend agent integration | Internal functions without external endpoints |

## Related stages

Do triggers this for completed backend endpoint work under either owner. Preserve existing Todo fragment paths and use the Plan-prefixed path for direct execution. Debug whether an integration mismatch is stale documentation or an implementation defect.
