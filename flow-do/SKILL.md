---
name: flow-do
description: "Implement an approved Plan directly or its assigned Todos, reusing appropriate tests and verifying the selected engineering scope. Record completion without accepting the feature or implying Git authorization."
---

# Flow Do

Follow the target project's interaction and artifact languages from [language policy](../_agents/language-policy.md); pass both to delegates.

Implement and validate the selected execution owner: an approved direct Plan, or a Todo when separate tasks are in use. The main session orchestrates decisions/review; an implementer executes unless inline mode is selected.

The assigned flow-do stage supervisor writes engineering state unless the handoff gives synchronization to the Flow Agent or explicitly assigns code-only execution. A host calling this worker a sub-agent does not alone change its logical role. Preserve explicit role limits and one writer. Inline use of the implementer prompt adopts its coding/verification rules; the reporting-only boundary applies to code-only children, not to the authorized stage supervisor.

## When to use

An implementation-ready Plan or confirmed Todo has applicable approval, scope and checks, and code/configuration/documentation must change. A missing Todo alone does not block direct Plan execution.

## Core disciplines

1. Separate orchestration from execution.
2. Match validation to the change and reuse tests rather than creating files per ticket.
3. Execute settled decisions; report uncovered blocking decisions rather than guessing.
4. Plan owns technical design and Spec product behavior; optional Todos own bounded task details. Direct execution uses the Plan's scoped checks/current record. Confirmed small Todos may contain intentionally omitted decisions.
5. If the plan cannot meet a product decision, use Step 3.5 understanding correction rather than silently deviating.
6. Child agents never commit; the main session owns commit cleanup/checkpoints.
7. Never commit or push without explicit user authorization, even when checks pass.

## Workflow

Read the [shared contract](../_agents/workflow-contract.md) and target tracker declaration before interpreting fields, states, or dependencies.

### Step 1: Select and claim

Follow the [execution-owner rules](../_agents/workflow-contract.md#Plan直做与可选Todo). A request may identify a Plan or Todo. For `Execution: direct`, use that Plan's engineering record without creating a Todo. For `Execution: todos`, select the relevant actual tasks. Existing applicable Todos/claims/dependencies cannot be bypassed by executing their parent directly; report conflicting ownership. Preserve legacy inference and explicit small-Todo omissions.

Read the exact Plan/Scope, applicable approval and Spec criteria, plus the Todo body when used. P<N> is optional; follow it when present without inventing one. A peer Plan's P1/approval is not a substitute. Native closed state is not approval; use the authoritative body.

Verify all actual blockers and external conditions. Resolved releases dependencies under the tracker; legacy code-complete needs declared semantics and engineering evidence. Before execution, change the selected owner's ready to claimed and record the executor (locally `By:` may accompany Status). Do not take another executor's claim; only explicitly confirmed stale claims may be reassigned.

Inspect existing evidence first. A resolved current owner with passing applicable checks needs no reimplementation. If code is implemented but required verification remains, continue those checks or return the exact verification handoff while keeping claimed; do not redispatch passed implementation. A partial assignment does not complete its whole Plan/Todo. Read-only status requests never claim work.

For multiple Spec versions, verify the selected Plan's current applicability from the Spec/INDEX registry and its scope/version evidence. An unaffected earlier binding may remain valid only with explicit unchanged-scope provenance; do not reject it or reimplement completed work solely for a global version bump. Changed/uncertain scope blocks only work relying on that unresolved provenance, not unrelated approved Plans.

Resolve the [functional acceptance owner](../_agents/workflow-contract.md#功能验收与票级关闭): Plan, otherwise Spec. Separate human functional acceptance from engineering checks. Align completion conventions before adopting the new flow without resetting historical states. If the user is confirming functional acceptance and no execution work remains, go directly to Step 6 rather than redoing closed tickets.

### Step 2: Confirm validation and existing test locations

Use the [shared validation rules](../_agents/workflow-contract.md#验证方式与测试组织):
- Locate the framework, matching seams/files, fixtures, and commands first.
- Use behavior tests for behavior/API/bugs, before/after regression for pure refactors, and applicable checks for docs/config/styles rather than artificial failures.
- Record the strategy and test locations; parameterize related cases, explaining genuinely necessary new files.
- Fill missing behavior-test boundary decisions; reuse existing authorization. Explain checks for non-runtime changes without inventing seams.

### Step 3: Execute and validate

Before assigning implementation, the stage supervisor checks the [execution task](../_agents/workflow-contract.md#执行任务与Todo): can the executor identify its first action, prepared inputs, bounded result and completion checks without inventing product rules or choosing the feature architecture? If not, refine the task or return the consequential gap to its owner before dispatch. The supervisor may prepare several settled tasks for one Todo or group related small Todos; keep their ordinary internal execution in the same context when useful, without a Flow Agent round trip per step.

Read execution-mode. Missing/invalid subagent/inline configuration defaults to subagent with a configuration notice; honor a task override. Apply the [selected-model rules](../_agents/workflow-contract.md#基础模型); inline keeps the main-session model.

In subagent mode, send the implementer:
- The specific execution task(s): result, available inputs and settled rules, prerequisites, permitted change boundary, and task-level completion checks/examples.
- The actual engineering owner (direct Plan or Todo), its current body/Status, assigned criteria and blockers; no nonexistent ticket is required.
- The shared contract and tracker state declaration, unless the adapter already appended the contract.
- The exact Plan/Scope and relevant design/optional P<N>, decisions, risks and anchors. Supply verifiable source references and relevant sections, not unrelated Plans/tasks/history. Intentional small-Todo omissions use its own decisions and skip Plan anchors.
- The applicable Spec version, seams and boundaries, including current unchanged-scope provenance for an earlier binding, or confirmed small-ticket equivalents.
- Commit-strategy path, validation approach, code/test/fixture locations, and required commands.
- The upper acceptance entry and pending human items, separated from mandatory ticket engineering checks.

The implementer verifies blockers, executes the prepared scope, reuses tests and reviews its diff. Inspect the result against the assigned scope and the owner's full criteria. A direct Plan includes its required Plan-wide integration/browser checks; completed coding alone is insufficient. Partial work or unrun checks keep the owner incomplete. Resolve consequential decisions with their owner; direction errors follow Step 3.5 rather than blind retries.

Inline execution follows the implementation/validation procedure in `_agents/implementer.prompt.md`; supervision and state writing remain with the actual assigned stage role. Code-only delegated children report and never claim/resolve records themselves. Both modes share the same engineering criteria.

### Step 3.5: Correct a wrong direction

Use when the ticket's technical approach conflicts with actual architecture or when an anchor that should already exist has unexpectedly moved/disappeared. A future target not yet due is not an error; honor its creation phase.

1. Inspect actual architecture, channels, flow, and boundaries. Explain why the assumption fails; locate unexpectedly renamed/moved symbols.
2. Update the owning Plan's design/anchors first, or a small Todo's decisions when no Plan exists. Revise affected execution scope/criteria and record the old assumption, correction and evidence. Preserve unrelated Plans and avoid copying anchors into task bodies.
3. Determine whether to revise the Spec:

| Correction | Meaning | Spec action |
|------------|---------|-------------|
| Understanding correction | Changes how the approach really works: channel, responsibility, or flow | Must update the Spec |
| Implementation detail | Names/parameters/internal structure without changed meaning | Keep in ticket/plan |
| New constraint/boundary | Compatibility, debouncing, validation, etc. | Update Spec if it affects later work or requirement understanding |

If the plan is technically unable to satisfy a product decision, report the conflict and obtain user confirmation before changing that product decision. Update the same plan body too.

4. For understanding corrections/necessary constraints, update the current Spec's approach, business flow, sequence, or decisions. Write locally or to the authoritative remote body; technical plan corrections stay in the independent Plan body, not Spec comments. Example stamp:

```
> 修正（ticket NN）：[一句话说明修正内容 + 依据]。原理解 [X] 在现有架构不成立，修正为 [Y]。
```

This corrects a still-working Spec in place, without a new version. `/flow-amend` versions already implemented requirements.

5. Redispatch the corrected execution scope. If the same owner produces direction errors on **two consecutive attempts**, stop automatic correction/redispatch for human alignment or a return to flow-spec; do not reset attempts by changing owner or execution mode.

### Step 4: Review engineering completion

Check the report on two axes:

**A. Completion:** Does code satisfy the selected owner's full engineering scope and checks? A direct Plan must cover all its owned criteria, required integrated checks and artifacts; a partial task result is not enough. Hand only genuine human product/experience acceptance to Plan/Spec with provenance. Required engineering checks must pass; explain inapplicable checks. Review test reuse, justified additions and observable behavior coverage.

**B. Evidence-based findings:**

| Severity | Meaning | Action |
|----------|---------|--------|
| P0 | Blocks completion: Spec conflict, failed tests, or drift | Fix before closing |
| P1 | Should fix before release: concrete smells/boundary gaps | Record and decide whether to fix now |
| P2 | Informational/readability note | Record without blocking |

Check drift against both product and technical decisions. Treat deviations as P0 and confirm whether to fix implementation or explicitly revise decisions. Invent no findings; state that there are no blockers when appropriate. Return P0/P1 for correction or a user decision.

**After the selected engineering scope, independently of human acceptance and Git:**
- Generate required `/flow-api` deliverables for changed external endpoints, using the actual Plan or Todo owner.
- Only after implementation, all required checks, review and artifacts pass, the designated supervisor/status writer records `Status: resolved` with concise current evidence. Children only report. If required verification remains, keep claimed and hand off its exact scope/code/evidence.
- A Todo synchronizes native close and reads back actual state. A direct Plan retains its Plan identity and stays open/review-pending for human Acceptance; resolved/open is expected at this owner, not a closure-sync error.
- Register real human acceptance items separately. Failed/unrun engineering checks cannot be moved upward to justify completion. Record commands/results and verifiable artifact links rather than filling the design with logs.
- Release applicable execution dependencies and continue eligible work. Report failed Todo close separately from engineering completion; do not invent closure, redo passed work or retry indefinitely.

### Step 5: Cleanup and commit independently

Read commit-strategy; if absent, request initialization. With Todos, per-ticket retains its existing boundary; for direct execution the corresponding unit is the selected Plan. Squash handles the authorized accumulated scope after its engineering work resolves. Keep configured values unchanged. Parked, unknown or failed work is incomplete.

Commit/push still requires explicit authorization. If the user defers committing, or this task is not preparing a commit, leave the working tree and record the later Git work. Do not force cleanup or a Git checkpoint merely to close tickets; continue eligible engineering work.

When preparing a commit, reuse existing explicit authorization:
1. Invoke `/flow-simplify` under execution-mode, scoped by commit-strategy and the user's limits.
2. Rerun checks after cleanup and regenerate changed contracts. Reopen affected tickets and recheck downstream dependencies on actual engineering regression; human functional checks stay above.
3. Present results and handle the human commit checkpoint. Commit only when explicitly authorized; otherwise preserve changes.
4. A deferred commit does not undo Step 4 closure. Reopen only for actual engineering issues. Keep Git, ticket completion, and functional acceptance distinct.

### Step 6: Upper-level functional acceptance

After the selected Plan's engineering work finishes, verify its direct record or actual Todos plus required Plan-wide checks. Zero Todos is not completion evidence. Hand the user its Plan/Spec acceptance entry and pending items, keeping the acceptance owner open until actual user confirmation.

On explicit acceptance, check the current version and engineering completion, record accepted plus evidence at the single owner, then close that acceptance item. Approach approval or Git authorization is not acceptance. Feedback records changes-requested and leads to scoped follow-on/regression tickets. Missing records remain unknown rather than inferred from closed tickets.

## Outputs and completion

Deliver verified changes/coverage, review results, the actual direct Plan or Todo engineering state, purpose-appropriate native closure, Git facts and required contracts. Engineering completion, human functional acceptance and commit authorization stay distinct.

When the user requests a local browser test pass after Do, `/flow-e2e` reuses this handoff and the relevant Todo/Plan/Spec to start or reuse the app and exercise the completed feature. It does not require creating a regression suite or run automatically after every Todo.
