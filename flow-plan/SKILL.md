---
name: flow-plan
description: "Design one or more independently implementable Plans from a confirmed Spec, honoring user count/grouping. Explain mechanisms, grounded change anchors and completion checks, obtain applicable approval, and hand off to Do with separate Todos only when needed."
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

Read the tracker and [shared contract](../_agents/workflow-contract.md#tracker-产物与-plan-引用). Locate the Spec's `Plans:`/legacy `Plan:` references; inspect each Scope, approval, Execution choice, engineering evidence, existing Todos and claims. Reuse matching artifacts on retries/amendment. Do not overlap in-flight work or silently repartition its ownership. Missing tracker declaration requires initialization, not a new store.

### Step 1: Reuse or gather code context

Reuse the `/flow-spec` context brief: usually `.scratch/<feature-slug>/context.md` locally, or linked material remotely. If it is missing and more code detail is needed, use `scout` according to execution-mode. A temporary brief is not a second authoritative copy of a remote plan.

### Step 2: Choose independent Plan scopes, then draft each blueprint

Apply the [Spec-to-Plans rules](../_agents/workflow-contract.md#Spec与多个Plan). Without an explicit count, the AI chooses one or several Plans from actual functional boundaries and coupling, and briefly explains the count. An explicit user count/grouping wins, including for a small requirement; make that many real Plans. Do not substitute one Plan's P1..Pn for peer Plan artifacts. If independent, nonempty and complete scopes cannot satisfy the request, show the concrete conflict and ask before changing the count or inventing work.

Check that the scopes collectively cover the confirmed requirement without duplicate ownership, each can be implemented/tested from the agreed baseline without another new Plan's output, and shared mutable anchors/contracts will not invalidate a peer. Splitting frontend/backend/testing phases does not establish independence. Settle conflicts before describing the Plans as independent; semantic independence also does not remove host directory locks.

For each scope, design an implementation a developer can start without inventing product policy or choosing the architecture. Ground the baseline, reuse and attachment points in actual code/tests. Explain the causal path from input through responsibilities, state/data changes and output, with the mechanisms that make the owned Spec rules hold. A list of components or “add API, update UI, test” is not an implementation design.

Expand relevant topics: module/data ownership, contract shapes and errors, validation/authorization boundaries, important algorithms/state transitions, consistency/concurrency, compatibility/migration and failure handling. State concrete ordering, invariants and outcomes where they matter; omit unrelated topics rather than filling a checklist. Compare real alternatives with consequences. Consequential unknowns require a bounded investigation/decision before dependent work; routine coding details stay with the implementer.

Choose the [execution owner](../_agents/workflow-contract.md#Plan直做与可选Todo) from actual needs. An approved, settled Plan normally goes directly to Do. Separate Todos support independent assignment/tracking, dependencies, host requirements or the user's request. Existing applicable Todos remain authoritative. Do not repeat task decomposition inside the design or embed full task bodies, per-task cases, status tables and logs in the Plan.

Save one body per Plan scope. Use this template for each, not a single document containing all peer Plans:

- **Lead with the approach, then explain why.** Briefly state how to implement, what to reuse, and where the main changes go. Link product background to the Spec rather than repeating the requirements.
- **Use concrete actions and outcomes.** For example, “保留现有 CSV 调用，增加 JSON 输出”. Avoid vague statements whose scope cannot be assessed.
- **State each fact once.** Connect technical choices to the implementation narrative; use a decision table only when it clarifies real tradeoffs. Centralize locations in change anchors and link existing contracts/ADRs instead of copying them.
- **Expand only where useful.** Compare real alternatives with actual tradeoffs. Do not invent options to fill the table or repeat reuse points, extra files, or risks that add no information.

Bracketed text below is authoring guidance; remove it from the final body.

```markdown
# <Feature> 实施蓝图

Parent: <current Spec file or issue reference>
Spec: <current Spec file or remote version reference>
Scope: <owned requirement/acceptance subset and actual Spec references>
Execution: <direct or todos, chosen under the shared ownership rules>
**状态**: 待 review
Acceptance: pending

## 方案概述

[Describe the verified current behavior, the chosen change and the end-to-end implementation path. Explain how responsibilities connect and why this approach satisfies the owned Spec criteria. Reference product background rather than repeating it.]

## 技术设计

[Explain the relevant interfaces/data, state transitions, responsibility boundaries and key mechanisms. Include precise conditions, ordering and failure outcomes where correctness depends on them. Label code-backed facts, chosen changes and unverified assumptions. Explain significant choices and actual alternatives in prose or a compact decision table.]

### 改动锚点

- [Existing attachment point `path#method` → target `path#method`: responsibility/behavior change and the execution phase that creates the target. For new modules use a real directory/module attachment point.]

[Keep existing P<N> design groups when referenced; add such grouping only when it makes a complex design easier to navigate. Do not create packages merely to map one-to-one to Todos.]

## 实施与验证

[Give the important implementation order and dependency basis, not a second set of task recipes. Connect each owned requirement/acceptance group to its design mechanism and applicable engineering checks. Name existing seams/tests/fixtures/commands, missing behavior coverage, compatibility/integration/browser checks and required deliverables as relevant. Describe specific risk → impact → verification, including actual unresolved preconditions.]

[Direct execution: include enough bounded scope, inputs and completion conditions to hand off to Do. Keep only a short current engineering record and evidence links; long test logs stay in existing test/host artifacts. Initialize Status under the shared rules after approval.]

[Todo execution: keep only real task links and one-line scopes once created. Tasks own detailed cases, claims, statuses and evidence; refer to this design. No empty placeholder Todos.]

## 功能验收

- [User-confirmed functional acceptance items from the Spec, linked to packages or tickets; track outstanding human experience/device acceptance here.]
- 验收记录：[Actual user confirmation or feedback. If not yet accepted, state that clearly; approach approval is not functional acceptance.]
```

**Content boundaries:**

- A Plan owns an independent functional scope and implementation-ready design. Its optional P<N> groups are local technical navigation, not mandatory tasks.
- Validation strategy and complete scoped engineering criteria must exist even without Todos. Direct execution keeps a compact current record on the Plan; separate Todos own their bounded cases, claims and evidence when used. Reference instead of duplicating them.
- Anchors describe locations and behavior, without line numbers, code, or pseudocode. Check existing attachment points before work; check targets after the responsible ticket or prerequisite creates them. Targets assigned to later tickets need not exist yet. For new modules without existing methods, name a real module/directory attachment point.
- **Change anchors are the location source.** Keep path/method mappings and target-creation phases here; tasks reference the Plan and relevant design group rather than copying location lists. Public contract identifiers may appear where needed to define the design. Update actual moved/renamed anchors in place under amend/Step 3.5, preserving future targets; a target not yet due is not stale.

Optional Todos identify the actual Plan; append an existing P<N> only when useful. `Plan: plans/import.md`, `plans/import.md#P1` and legacy `plan.md#P1` are valid. A peer Plan's P1 is different. Direct execution takes the Plan reference itself, without manufacturing a Todo or self-reference.

### Step 3: Cover risks and validation

- Walk the design against every owned Spec scenario/criterion: input → mechanism/responsibility → state/output → check. The causal explanation, anchors and validation must agree. Do not approve a list of components, vague “handle errors” statements or “tests pass” as the whole completion criterion.
- Verify actual reuse/attachment points and distinguish future targets from missing existing code. Make relevant contracts, failure/concurrency assumptions, prerequisites and required integration/delivery checks explicit. Keep unknown material decisions visible and block dependent execution until settled. Expand only actual complexity; do not require irrelevant design topics or code-level recipes.
- State calling preconditions and error/ownership semantics where the mechanism depends on them. A newly introduced observable failure or changed commit/rollback responsibility is not silently an implementation detail. Compare it with the confirmed contract and ask about any material gap before approval; successful local probes under selected conditions do not establish every public guarantee.
- Keep validation compact: trace criterion groups to mechanisms, test boundaries and required checks. Detailed datasets, fixture code, timing recipes and per-case execution logs belong in existing tests/host artifacts or a bounded Do handoff, not a second Todo catalog inside the Plan. Link product acceptance criteria rather than restating the whole Spec.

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
- **Correct the Spec:** If implementation shows that a product decision is technically infeasible, do not improvise around it. Follow the understanding-correction path in `/flow-do` Step 3.5, revising the Spec so product intent and technical reality agree.
