---
name: flow-amend
description: "Use when an implemented feature's behavior or constraints change and existing Spec, Plan or acceptance records must evolve."
---

# Flow Amend

Follow the target project's interaction and artifact languages from [language policy](../_agents/language-policy.md); pass both to delegates.

Evolve an implemented feature incrementally from its existing Spec rather than restarting the entire workflow.

## When to use

- Existing Spec/Todos were implemented; Git commit status is tracked separately.
- Fields, behavior, boundaries, or local requirements change.
- Repeating the complete requirements workflow would be disproportionate.

## Core disciplines

1. Ask only about the changed part.
2. Distinguish an increment from a redesign; small patches must not conceal a fundamental change.
3. Freeze old Specs; write a separate version such as spec-v2.md.
4. Distinguish the effective version from the [pending revision](../_agents/workflow-contract.md#spec-review). Follow inherited rules back to their source.
5. Reuse each affected scoped Plan artifact, not plan-vN or Spec comments; preserve unaffected peer Plans.
6. Before classifying depth, briefly steelman the change's true intent: restate it, examine both directions, and find decisive variables. Apply the global AGENTS.md significance criteria, including architecture, scope, cross-module impact, alternatives, user behavior, and irreversibility.

## Workflow

### Step 1: Read current state

Read the [shared contract](../_agents/workflow-contract.md), tracker, and execution-mode (missing defaults to subagent for later scout work).

Look for an outstanding review first. On resume, match the user's reply to the saved candidate and its base. Continue that review in Step 4.5 or recover a partially completed promotion in Step 5. Reuse unchanged decisions and the same draft path.

Read INDEX/current Spec and all `Plans:` or legacy `Plan:` references, their Scope/version bindings, own Todos and existing approval/acceptance. Identify which confirmed change affects which Plan's requirements, contracts or mutable anchors; do not treat all peers as affected by default. Record unchanged-scope evidence for peers carried forward under an earlier binding. Missing local .scratch does not imply a remote artifact is absent. If no Spec is locatable, use the requirements workflow.

### Step 2: Discuss only the change

Do not repeat unchanged requirements. Example:

```
当前 spec-vN 的方案是 X。你说要变动，具体变什么？

- 哪个决策/模块/字段要改？
- 改成什么？
- 为什么变？（新需求 / 原方案有问题 / 外部约束变了）
```

### Step 3: Confirm depth

Classify depth for the affected scope. A redesign inside one independent Plan does not by itself invalidate unrelated Plan scopes; verify actual shared contracts/anchors before expanding the impact or resetting peer approval/acceptance.

Classify the change and present the judgment:

| Depth | Signals | Action |
|-------|---------|--------|
| Surface | Fields, copy, boundary checks, defaults | Draft the changed rules and examples |
| Local | A local change in observable behavior | Draft the delta and affected boundaries |
| Fundamental | Architectural assumptions, main flow, non-goals, or most decisions overturned | Stop incremental work and recommend `/flow-spec` |

For a fundamental change, explain the concrete issue, for example:

```
这个变动动摇了 spec 的核心决策（具体：[哪条]）。
在原 spec 上打补丁会在烂地基上续建。
建议：重新走 /flow-spec 生成全新 spec。
仍要强制增量吗？（不推荐）
```

Reuse the user's confirmation of the changed scope and depth when already given. It authorizes drafting only. Pure implementation corrections that leave the product and validation agreement intact stay with the Plan and Do.

### Step 4: Write the next Spec

For an increment, create or revise local `spec-v(N+1).md`. Remotely retain the tracker's version convention. Preserve the effective body and links during review. In a team the designated Spec writer handles drafting and review with flow-spec, using this delta format.

```markdown
# <Feature> Spec v(N+1)

Parent: <沿用已确认的 Epic；没有则 none>
Plans: <全部适用 Plan 的真实引用与负责范围；无则 none，旧单 Plan: 兼容>
Revision: <本次审阅修订标识>
Spec review: pending

> 本版本是对 v(N) 的增量变更，只记录变动点。完整背景见 v(N)。

## 本次变动（v(N) → v(N+1)）

### <受影响的页面、功能或业务操作名>
[引用旧版对应段落，说明哪项条件、操作或反馈发生了什么变化以及原因。就近更新受影响的原型、文案、语音及验收示例。已知布局变动但缺原型时，按 `/flow-spec` 的写法绘制文字线框。按实际变动范围重复本节。]

### 变动的模块影响
[文字列出新增/修改/不受影响的模块与原因]

### 变动的功能流程（如涉及）
[参照 diagram-guide，用 flowchart 画受影响的业务路径、判断与结果，标明与原流程的衔接；无变化时明确沿用旧版流程]

### 变动的时序（如涉及）
[参照 diagram-guide 时序图规范，只画受影响的调用段]

## 不变的部分
[引用上一版仍适用的范围、功能规则和验收边界，沿用其实际标题或标识。]
```

Keep stable scenario references. Show old → new rules, affected acceptance examples, and the source of inherited rules. Check changed paths, diagrams and exceptions against the effective behavior across all inherited versions. Avoid copying earlier Specs.

### Step 4.5: Register and review the saved revision

Apply the [Spec review rules](../_agents/workflow-contract.md#spec-review). Link the pending draft in INDEX or the tracker **before waiting**. Keep the effective version, Plan bindings, claims, acceptance and history intact. Present the saved link, revision, delta, unaffected scope and checks. Wait for the user's explicit decision on this content.

For feedback, revise the same candidate and present its new revision. If the base changed, reconcile before promotion. Only a matching reply permits Step 5. In Multica return the reply and revision to Flow once for verification and scoped Planning.

### Step 5: Update the current-version entry

After confirmation, promote the candidate under the shared rules. Retain the Plan/Todo [navigation hierarchy](../_agents/workflow-contract.md#归属层级与列表展示) and evolution history. The following shows the promoted state.

```markdown
# Feature: <feature>

**当前版本**: [spec-v(N+1).md](spec-v(N+1).md)（执行前核对本版本及各 Plan 的适用范围／版本）

Plans: <保留所有适用 Plan 及其当前范围／版本引用；旧 plan.md 可继续使用>

## 层级
[保留既有链接，标记当前规格及历史票版本；Step 6 保存新票后追加其真实链接，不重复保存状态]

## 演进
- [v1](spec.md) [一句话概括]
- [v(N+1)](spec-v(N+1).md) [本次变动概括]
```

Update the existing current-version entry with all applicable Plan references, changed scopes and explicit unchanged-scope provenance. Synchronize affected Plan bindings in Step 5.5; unchanged peers may retain valid earlier bindings. Do not create a local INDEX master for a remote tracker. Missing provenance is reported, not guessed from the largest issue number/newest comment.

The current entry must reference this confirmed Spec. Before writes, reread the entry and relevant Plan scope/version/parent facts against Step 1. Do not overwrite concurrent repartitioning or silently drop a peer from the registry; report the actual conflict.

### Step 5.5: Update affected Plans in place

For each affected scope, reuse its actual Plan file/issue and any referenced design groups:
- Revise the implementation mechanisms, anchors, risks and engineering checks caused by the change. Preserve history and target-creation phases; do not renumber unrelated groups or reduce the update to a feature summary.
- Bind the changed scope to the confirmed new Spec version. Synchronize authorized Parent/navigation changes under the same-feature fresh-read rules; do not force a foreign parent or move historical Todos.
- Add a brief version/change reason. Apply the [Plan readiness review](../flow-plan/SKILL.md#readiness) under actual user/delegated authority before preparing changed work.
- Reset acceptance only for changed functional items, retaining their prior user evidence. Preserve peer approval, accepted scope and completed Todos. Reference-only navigation updates do not reset those states.

For unaffected Plans, record the scope/contract comparison in the current change entry and leave their implementation decisions, approval/acceptance and Todos intact. Do not reopen, re-review or recreate their work merely for the global Spec version bump. A genuinely new independent scope may add a Plan using AI-selected boundaries or the user's explicit count/grouping; do not duplicate or overlap existing current scopes. Repartitioning active/claimed work needs actual ownership reconciliation, not a silent reparent.

Choose the affected scope's execution owner under the shared rules. Existing current Todos/claims stay authoritative. With no conflicting current tasks, an approved increment may execute directly; preserve prior evidence/history and initialize only its new engineering work. Unaffected Plan Execution/Status/approval/acceptance remain intact. Optional Todos belong to the actual Plan and any relevant existing group; comments do not become a second design master.

### Step 6: Prepare follow-on execution

For direct execution, update only the affected approved Plan's engineering record to ready with its new scope/checks and real blockers; retain previous completion evidence as history. Do not create a Todo or embed a detailed task list merely for the version increment. For separate work records, use flow-todo and the rules below. Never switch owners to evade an existing claim or failed check.

Continue local numbering after the highest Todo across the feature, not separately per Plan. Remotely use returned IDs. Backlink each new Todo only in its actual owning Plan/INDEX branch, start ready and preserve historical resolved work.

```
issues/
├── 01-xxx.md  (resolved)
├── 02-xxx.md  (resolved)
├── 03-xxx.md  (resolved)
└── 04-yyy.md  (新，ready)   ← 本次变动
```

Keep Spec provenance separate from the qualified Plan, e.g. `Spec: spec-v2.md`, `Plan: plans/import.md#P1` or the actual remote Plan issue/P<N>. Legacy plan.md remains valid. Preserve explicit small-change omissions. Blockers within a Plan must be real; a new peer-Plan dependency requires revisiting the independent partition rather than hiding it in a Todo.

A new Todo's Parent is its actual Plan or declared fallback, not the old Todo it continues or an arbitrary peer Plan. Maintain real local/native navigation and type labels using only configured Projects. Do not rewrite historical versions, parents or states merely for a Spec change.

### Step 7: Hand off to implementation

Use flow-do for eligible direct Plans or actual Todos, with exact scope/version, relevant design and checks. Preserve any existing qualified groups. Unaffected independent Plans continue under valid provenance without waiting for this changed scope.

## Outputs

- Before confirmation, a linked draft with the baseline preserved. After confirmation, the promoted Spec and updated evolution entry.
- After promotion, a complete Plan registry with only affected artifacts changed and any justified independent Plan added.
- After technical approval, a direct record or required new Todos, preserving feature-wide numbering and exact provenance.

## Boundaries and related stages

Use this for surface/local evolution and traceable history. Fundamental changes return to `/flow-spec` with the prior baseline preserved. Ready direct Plans and Todos use `/flow-do`. Scout may inspect current code in Step 1 according to execution-mode.
