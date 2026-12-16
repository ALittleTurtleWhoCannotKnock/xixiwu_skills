# Dev Flow Skills Architecture

**English** | [简体中文](./architecture.zh-CN.md)

```mermaid
flowchart TB
    subgraph DEV["01 / Developer"]
        init["/flow-init<br/>Four settings"]
        specConfirm["Confirm the saved Spec<br/>Product rules + boundaries"]
        checkpoint["Commit checkpoint"]
        acceptance["Human functional acceptance"]
    end

    subgraph MAIN["02 / Main session (coordination)"]
        grill["/flow-clarify<br/>Align requirements"]
        spec["/flow-spec<br/>Product Spec + seams"]
        plan["/flow-plan<br/>Implementation design + applicable review"]
        tickets["/flow-todo<br/>Optional independent work records"]
        implement["/flow-do<br/>Implement, verify + Step 3.5 correction"]
        verify["Integrated checks<br/>/flow-e2e for browser paths"]
        find["/flow-status<br/>Read-only progress snapshot"]
        amend["/flow-amend<br/>Evolve an implemented Spec"]
        commit["Commit<br/>Follow commit-strategy"]
    end

    subgraph SUB["EX / Execution sub-agents"]
        scout["scout<br/>Code reconnaissance → context.md"]
        implementer["implementer<br/>Implement and verify; reuse tests"]
        simplifier["simplifier<br/>Cleanup before committing"]
        contractwriter["contract-writer<br/>API contracts"]
        exporter["exporter<br/>Session export"]
    end

    subgraph OUT["04 / Artifacts"]
        config["docs/agents/<br/>Four settings"]
        scratch["Tracker artifacts<br/>Spec / Plans / Todos / API contracts<br/>Local files or independent remote issues"]
        code["Code + tests<br/>Working tree"]
    end

    init --> grill
    init -. writes .-> config
    grill --> spec
    spec --> specConfirm
    specConfirm --> plan
    plan --> implement
    plan -. separate tracking needed .-> tickets
    spec -. writes .-> scratch
    plan -. writes .-> scratch
    tickets --> implement
    implement --> verify
    verify -->|Defect| implement
    verify -->|Engineering checks pass| acceptance
    acceptance -->|Requirement change| amend
    amend -->|Saved delta for review| specConfirm
    checkpoint --> commit

    spec -. delegates .-> scout
    scout -. produces .-> scratch
    implement -. delegates .-> implementer
    implementer -. produces .-> code
    verify -. passed and separately authorized .-> simplifier
    simplifier -. reports .-> checkpoint
    implement -. endpoints involved .-> contractwriter
    contractwriter -. writes .-> scratch
    find -. read-only scan .-> scratch
```

## Multica collaboration

```mermaid
sequenceDiagram
    actor U as User
    participant F as Flow
    participant S as Spec writer
    participant P as Planning
    participant D as Development
    participant V as Verification
    U->>F: Request a feature or change
    F->>U: Present the complete scope
    U-->>F: Agree to drafting
    F->>S: Assign the Spec with the reply
    S->>U: Present saved revision and checks
    U-->>S: Confirm this content
    S-->>F: Return revision and evidence
    F->>P: Verify effective revision and request planning
    P-->>F: Design, review and prerequisites
    F->>D: Assign eligible Plan or Todo
    D-->>F: Implementation evidence and remaining checks
    F->>V: Assign applicable integrated checks
    V-->>F: Expected, observed and outstanding results
    alt Checks failed or unrun
        F->>F: Keep work incomplete and arrange repair or verification
    else Engineering complete
        F->>U: Deliver evidence and acceptance entry
        U-->>F: Functional verdict
    end
```

Require the user's answer for the revision presented. Show revised content again and return scope changes to Flow. Respect actual technical review delegation and separate Git authorization.

## Swimlanes

| Lane | Responsibility |
|------|----------------|
| 01 / Developer | Invoke commands and provide human checkpoint confirmation |
| 02 / Main session | Coordinate flow-clarify → flow-spec → confirmed/reviewed flow-plan → flow-do, with optional flow-todo, Step 3.5 corrections, flow-status and flow-amend |
| EX / Execution sub-agents | Execute bounded work: scout, implementer, simplifier, contract-writer, and exporter; never commit |
| 04 / Artifacts | Settings, tracker-owned Spec/Plans/Todos/API contracts, local version index or remote provenance, code, and tests |

## Key transitions

- **Main path:** flow-init → flow-clarify → flow-spec → human Spec confirmation → reviewed flow-plan → flow-do. Commit follows its separately authorized human checkpoint.
- **Design and execution:** Spec defines precise product behavior and acceptance examples. Each independent Plan explains implementation mechanisms, anchors and checks, then executes directly or uses optional independent Todos. AI honors user count/grouping, existing claims and real host isolation. Plans retain compact records/light task indexes; detailed task bodies/logs remain separate.
- **Incremental evolution** keeps the effective baseline while a saved delta awaits review. Promote after confirmation and update affected Plans and checks, preserving unaffected approvals and acceptance.
- **Delegation (dotted arrows):** flow-spec → scout; flow-do → implementer / simplifier / contract-writer.
- **Versions and state:** locally, INDEX identifies the current Spec; remotely, verify tracker version references against each Plan's `Spec:`. Todos separate `Spec:` and `Plan:`. Default states are `ready → claimed → resolved`, with `parked` for deferred work; legacy `code-complete` follows the tracker declaration only. Once implementation, required engineering checks, review, and required artifacts pass, resolve automatically and synchronize/verify remote closure. Squash does not delay downstream engineering work. Human functional acceptance belongs to Plan, otherwise Spec; Git needs separate authorization. Neither delays qualified Todo closure. See `_agents/workflow-contract.md`.
- **Human checkpoint:** simplifier report → human confirmation → commit.
- **Engineering and acceptance:** direct Plan Status resolves only after all its required engineering/integration/browser checks and artifacts pass; keep its human acceptance owner open/review-pending. Optional Todos follow engineering auto-close. No task count or host completion implies whole-scope completion or acceptance.

## Design principles

- **Separate coordination from execution:** the main session decides; sub-agents execute.
- **Settle decisions upstream:** Spec owns product decisions, Plan technical choices, and Todo execution details. Workers stop and report uncovered decisions.
- **Artifacts are inputs:** local files or remote Spec/Plan/Todo issues drive implementation. A remote Plan's current approach lives in its own issue body with backlinks; configuration determines the authoritative store.
- **Close the correction loop:** implementer reports a direction error → Step 3.5 routes technical corrections to Planning and changed behavior back to Spec review → redispatch when ready. Two consecutive errors stop automatic retries for human alignment.
