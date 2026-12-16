---
name: flow-plan
description: "Use when a confirmed Spec needs an implementation design, independent scope decisions, technical review or a handoff to development."
---

# Flow Plan

Follow the target project’s interaction and artifact languages from [language policy](../_agents/language-policy.md); pass both to delegates.

## When to use

- The Spec has been confirmed through `/flow-spec`.
- Technical choices and an implementation path must be settled before development.
- The user wants to review the approach before tickets and implementation.

## Core disciplines

1. **Separate decisions.** The Spec owns product intent and boundaries. The plan settles technical choices, algorithms, and implementation paths for ticketing and implementation.
2. **Review before execution.** Each Plan needs applicable user approval or explicitly delegated technical review before Do or Todo creation. Reuse valid authorization for the current approach.
3. **One current artifact per Plan scope.** A Spec may have multiple independent Plans. Reuse each scope's existing file/issue, including legacy `plan.md`; do not create plan-vN for a revision or replace several Plans with P<N> packages in one document.
4. **Expose uncertainty.** Distinguish facts, choices, and assumptions to verify. State each risk's impact and validation method; do not present untested assumptions as conclusions.

## Workflow

### Step 0: Locate the tracker and existing references

Verify the [confirmed Spec revision](../_agents/workflow-contract.md#spec-review) and user reply for the selected scope. If a change awaits review, stop planning that scope and name the missing decision. A draft or approved older Plan cannot authorize the change.

Read the tracker and [shared contract](../_agents/workflow-contract.md#tracker-产物与-plan-引用). Locate the Spec's `Plans:`/legacy `Plan:` references; inspect each Scope, approval, Execution choice, engineering evidence, existing Todos and claims. Reuse matching artifacts on retries/amendment. Do not overlap in-flight work or silently repartition its ownership. Missing tracker declaration requires initialization, not a new store.

### Step 1: Reuse or gather code context

Start with the /flow-spec brief (`.scratch/<feature-slug>/context.md` or linked material). Check its revision, working-tree scope and known omissions against current code. Refresh only stale or missing evidence with scout under execution-mode. A temporary brief never replaces a remote Plan.

### Step 2: Choose independent Plan scopes, then draft each blueprint

Apply the [Spec-to-Plans rules](../_agents/workflow-contract.md#Spec与多个Plan). Explain the count and scope split against the verified baseline. Honor explicit count/grouping, check shared mutable anchors, and surface real conflicts. Allocate every in-scope scenario once, leaving whole-feature checks with the Spec.

For each scope, design an implementation a developer can start without inventing product policy or choosing the architecture. Ground the baseline, reuse and attachment points in actual code/tests. Explain the causal path from input through responsibilities, state/data changes and output, with the mechanisms that make the owned Spec rules hold. A list of components or “add API, update UI, test” is not an implementation design.

Expand relevant topics: module/data ownership, contract shapes and errors, validation/authorization boundaries, important algorithms/state transitions, consistency/concurrency, compatibility/migration and failure handling. State concrete ordering, invariants and outcomes where they matter; omit unrelated topics rather than filling a checklist. Compare real alternatives with consequences. Consequential unknowns require a bounded investigation/decision before dependent work; routine coding details stay with the implementer.

Choose the [execution owner](../_agents/workflow-contract.md#Plan直做与可选Todo) from actual needs. An approved, settled Plan normally goes directly to Do. Separate Todos support independent assignment/tracking, dependencies, host requirements or the user's request. Existing applicable Todos remain authoritative. Do not repeat task decomposition inside the design or embed full task bodies, per-task cases, status tables and logs in the Plan.

Write one body per scope. Lead with the chosen approach and why it works. Keep each fact once, use actual scenario references and omit irrelevant sections. For a direct Plan example see [notification review](../_agents/examples/notifications.zh-CN.md). Remove the bracketed guidance.

```markdown
# <Feature> 实施蓝图

Parent: <current Spec file or issue reference>
Spec: <current Spec file or remote version reference>
Scope: <owned requirement/acceptance subset and actual Spec references>
Execution: <direct or todos, chosen under the shared ownership rules>
**状态**: 待 review
Acceptance: pending

## 方案概述

[State the change, what to reuse, and how it produces the required result. Link to the Spec for product context.]

## 现有实现

[Identify the verified code/test baseline, current behavior, reuse points, constraints and any unverified assumptions. Fold into the summary for simple work.]

## 技术设计

[Trace inputs through module responsibilities and state changes to outputs. Include relevant contract/data shapes, consistency, failure, recovery and compatibility rules. Explain significant tradeoffs. A module diagram belongs here only if it clarifies a complex design.]

### 改动锚点

| 场景 | 现有位置与职责 | 目标行为与创建阶段 |
| --- | --- | --- |
| [Spec ID or heading] | [verified path#symbol or directory] | [mechanism, target and when it must exist] |

[Retain referenced P<N> groups. Introduce groups only for useful design navigation.]

## 实施顺序与验证

[Identify the first action, inputs, permitted boundary and real prerequisites. Explain risks, their impact and the affected checks. Use the project's actual commands, existing tests and fixtures. Group checks with common coverage.]

| 场景 | 验证入口与动作 | 可观察的通过条件 |
| --- | --- | --- |
| [same reference] | [command or path, environment and input] | [expected output or retained state, including failure behavior] |

## 功能验收

- [Link owned Spec scenarios and provide short user steps and expected results. Identify outstanding device or experience checks.]
- [Actual user confirmation or feedback. If not yet accepted, say so.]

## 执行记录

[After approval use a compact direct record with Status, actual blockers, latest evidence and remaining checks, or a light list of actual Todo links and their one-line scopes. Omit empty placeholders.]
```

**Content boundaries:**

- A Plan owns an independent functional scope and implementation-ready design. Its optional P<N> groups are local technical navigation, not mandatory tasks.
- Validation strategy and complete scoped engineering criteria must exist even without Todos. Direct execution keeps a compact current record on the Plan; separate Todos own their bounded cases, claims and evidence when used. Reference instead of duplicating them.
- Anchors describe locations and behavior, without line numbers, code, or pseudocode. Check existing attachment points before work; check targets after the responsible ticket or prerequisite creates them. Targets assigned to later tickets need not exist yet. For new modules without existing methods, name a real module/directory attachment point.
- **Change anchors are the location source.** Keep path/method mappings and target-creation phases here; tasks reference the Plan and relevant design group rather than copying location lists. Public contract identifiers may appear where needed to define the design. Update actual moved/renamed anchors in place under amend/Step 3.5, preserving future targets; a target not yet due is not stale.

Optional Todos identify the actual Plan; append an existing P<N> only when useful. `Plan: plans/import.md`, `plans/import.md#P1` and legacy `plan.md#P1` are valid. A peer Plan's P1 is different. Direct execution takes the Plan reference itself, without manufacturing a Todo or self-reference.

<a name="readiness"></a>
### Step 3: Check readiness for development

Assess whether a developer with no discussion history could implement this design. Check these questions against the actual sources. Record only the decisions, evidence and gaps that matter in the Plan.

| Question | Evidence to inspect |
|---|---|
| Is the scope settled? | Confirmed revision and complete, non-overlapping scenario coverage |
| Is the baseline real? | Existing symbols, test locations, reuse points and creation phases for future targets |
| Will the mechanism work? | Inputs, responsibilities, data changes and outputs under real calling conditions |
| Can work begin? | First action, boundaries, owner, dependencies and explicit blockers |
| What can fail? | Important failure outcomes, retries or recovery where relevant, and risk-specific checks |
| How will we know? | Each owned scenario → mechanism → runnable check with expected result, including required integration and deliverables |

Resolve material unknowns before approval. Return new observable errors or changed transaction/rollback guarantees to the product owner when the confirmed contract does not cover them. A local probe alone cannot establish a public guarantee. Record external prerequisites as blockers and verify them before dispatch. Do not add a document or approval round for this check.

### Step 4: Save a reviewable draft

Save the draft before presenting it:

- **Local:** Reuse each matching Plan's path. Existing `plan.md` remains valid; new peer scopes use `.scratch/<feature>/plans/<scope-slug>.md`. Backlink every Plan under the Spec's `Plans:` list (singleton `Plan:` is compatible), with only actual optional Todos nested in INDEX. Do not rename old artifacts or create empty task directories.
- **GitHub/GitLab:** Create/update one **independent Plan issue body per scope**, each owned by the Spec. Backlink the complete Plan list from the Spec and list only each Plan's own Todos. Migrate old comment-only plans with history/evidence retained; never treat issue numbers as Plan counts/versions.
- Follow the [ownership and navigation rules](../_agents/workflow-contract.md#归属层级与列表展示) for `Parent:`. On GitHub, make the Plan a native sub-issue of the Spec, with a `[Plan]` title and the relevant type label. Query and reuse relationships on retries. Report capability, permission, or parent conflicts; Markdown links alone do not prove native synchronization.
- Under the [acceptance rules](../_agents/workflow-contract.md#功能验收与票级关闭), each Plan owns its acceptance subset, initially pending unless valid existing evidence applies. Transfer only its items from Spec-owned acceptance, leaving links. Keep genuinely Spec-wide checks at the Spec; do not duplicate the same mutable item or reset another Plan's accepted scope.
- Mark the body `**状态**: 待 review`. Existing explicit approval of this approach may be recorded directly as 已批准, without asking again. Otherwise save the draft and wait for review; do not create tickets.

Present all Plan references with the chosen count/user directive, scope coverage and independence basis, then highlight per Plan:

- The recommended approach and principal tradeoffs.
- The selected execution owner, implementation order and actual dependencies; optional task boundaries where needed, with no hidden peer-Plan prerequisite.
- Decisions still open and risks needing verification.

Focus the review summary on what affects approval, referencing the relevant entries. Do not repeat the whole plan at its end.

**Applicable approach approval is required before Do or optional Todo creation.** Reuse actual delegated review from flow-run; otherwise obtain user approval, which may cover several identified Plans. A requested count alone is not approval. One waiting Plan does not block another approved independent scope.

### Step 5: Save and hand off

- Update each same-scope Plan artifact, preserving Parent/Spec/Scope and relationships. Record its approval and actual evidence independently. INDEX stores navigation, not copies of approval stamps.
- After approval, prepare the selected execution path once. For direct, initialize the Plan's engineering Status/real blockers and concise completion record, preserving existing claims/evidence on retries, then hand the Plan to `/flow-do`. For todos, invoke `/flow-todo` only where separate work records are needed and hand actual task references to Do. The Plan keeps only their index.
- Approach approval permits implementation only. Keep `Acceptance` awaiting actual user functional acceptance; closed tickets or permission to commit do not make it accepted.
- Preserve existing acceptance state and confirmation records. Reset to pending under /flow-amend rules only when confirmed functional/acceptance scope changes, not because the skill reran or its template was reapplied.
- Hand execution/status the actual Plan reference, Execution choice, relevant design and Spec criteria, authority and required checks. Source references remain available; do not send unrelated Plans/tasks/history as context.
- Backlink each Todo only under its owning Plan and update INDEX/native relationships. `/flow-amend` updates the same affected Plan bodies while preserving peer scopes; comments hold discussion/change reasons only.

## What belongs in the plan

| Include | Leave elsewhere |
|---------|-----------------|
| Technical choices: libraries, algorithms, paths | Product intent, boundaries, non-goals → Spec |
| Causal implementation design, risks and scoped engineering checks | Separate task bodies, case details and logs → optional Todos/test artifacts |
| Direct execution's compact current record, or a light Todo index | Duplicated task Status tables and historical logs |

## Boundaries

| Use this skill | Use another path |
|----------------|------------------|
| The Spec is confirmed and the approach needs planning | Unaligned requirements → `/flow-clarify` |
| The approach needs user review before implementation | One-ticket small changes → `/flow-todo`, no plan required |

## Related stages

- **Input:** Product Spec, optionally the `/flow-spec` code-context brief.
- **Output:** One or more independently scoped Plan files/issues with distinct identity, approval/acceptance and change anchors, plus the Spec's full Plan list.
- **/flow-amend:** Update affected Plan bodies/anchors and provenance in place. Preserve unaffected scopes under the shared version-applicability rules; do not treat every Spec version bump as a new Plan set.
- **Implementation conflicts** follow `/flow-do` Step 3.5. Return changed product decisions to the designated reviewer and obtain confirmation of the revised Spec before dependent work resumes.
