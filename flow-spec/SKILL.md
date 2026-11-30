---
name: flow-spec
description: "Define confirmed product behavior in a four-section Spec: scenarios, rules, observable outcomes, acceptance examples and module boundaries. Ground flows and checks in actual requirements; leave implementation design to /flow-plan."
---

# Flow Spec

Follow the target project's interaction and artifact languages from [language policy](../_agents/language-policy.md); pass both to delegates.

## When to use

- Requirements are aligned through `/flow-clarify`.
- A reviewable, traceable product document is needed.
- Collaborators need shared context.

## Core disciplines

1. **Keep four sections:** problem, non-goals, approach, and module impact.
2. **Analyze test seams**, preferring existing boundaries.
3. **Make non-goals explicit** to prevent scope creep.
4. **Identify affected and unaffected modules.**
5. **Own product intent, not implementation.** Answer what to do, exclude, and assign. Libraries and implementation choices belong to `/flow-plan`.
6. **Examine significant decisions before recording them.** Briefly steelman disputed product choices: restate intent, examine both directions, and identify decisive variables before filling the key-decision table. Apply the global AGENTS.md significance criteria: cross-module impact, alternatives, non-goals, architectural conflict, user-visible behavior, or irreversibility.
7. **Specify behavior, not feature slogans.** For each owned scenario, identify actor/entry, prerequisites, inputs/actions, applicable rules, observable result/state and important failure/exit behavior. Explain exact conditions behind diagram labels such as “valid” or “failed”. Include relevant confirmed limits, permissions and compatibility constraints; do not invent defaults, thresholds, retries or product policy to complete a template.

## Workflow

### Step 0: Choose the optional HTML review

Before gathering code context or drafting, ask in the interaction language whether this invocation should also produce an HTML Spec review: “本次是否额外生成 HTML 规格阅读版？需要 / 不需要”. Reuse an explicit choice in the current request or this invocation's conversation; do not ask twice. Otherwise wait for the answer, without saving a guessed choice or generating HTML.

The choice applies only to this invocation, not a project/global default. Declining keeps the normal Spec workflow without reading the HTML generation guide or template. Accepting adds a derived reading view; the declared Markdown file or remote Spec issue remains authoritative. No separate requirements-clarification page is produced.

### Step 1: Gather code context

Read `docs/agents/execution-mode.md`; missing means subagent by default. Respect a task override.

In subagent mode, send a read-only scout to the relevant code and save a concise `.scratch/<feature-slug>/context.md` brief with `Files Retrieved / Key Code / Architecture / Existing Seams / Start Here`.

In inline mode, the main session follows `_agents/scout.prompt.md` directly. In either mode, use `CONTEXT.md` terminology and respect existing `docs/adr/`; if absent, continue from code and discussion.

The scout prompt is the sole discovery source. Its brief feeds seam analysis, `/flow-todo`, and `/flow-do`.

### Step 2: Analyze seams

First classify the change under the [shared validation rules](../_agents/workflow-contract.md#验证方式与测试组织). Seam analysis below concerns behavior tests. For documentation, configuration, styles, or refactors, explain applicable checks without inventing runtime boundaries.

Reuse the brief's Existing Seams first. Prefer higher-level existing boundaries:

```
高层接缝（优先）     例：HTTP API、CLI 命令
    ↓ 测试外部行为，不触及内部实现
中层接缝            例：Service 层接口、Repository 接口
    ↓ 测试模块间交互
低层接缝（避免）     例：私有函数、内部工具类
    ↓ 测试实现细节，重构时易破坏
```

Cover the feature's main external behavior. Add another boundary only for a distinct risk, not to duplicate tests at every internal layer. Confirm the proposed boundaries with the user, for example:

```
我建议在以下 seams 测试：
- HTTP API 层：POST /exports（现有 seam，直接复用）
- 不新增 Service 层测试（内部实现可能变化）

是否符合你的预期？
```

### Step 3: Draft the Spec

Use the four-section structure below, expanding actual decisions and mechanisms of the user journey rather than filling every topic mechanically. State each rule once, using stable requirement/scenario references where Plans or checks need traceability. Tables may organize precise rules; prose must still explain how the journey and branches work. Reuse existing requirement IDs rather than creating competing numbering.

Follow `_agents/diagram-guide.md`: put a business `flowchart` in the approach and a `sequenceDiagram` for participant interactions. Ground branches in the written rules. Sequence participants express actual product responsibilities; use an endpoint/contract only when already established or explicitly confirmed. New API/schema/library/transaction choices belong to Plan. Keep module impact as prose and diagrams in fenced `mermaid` blocks.

The template illustrates structure; localize human-readable prose under the language policy while preserving protocol fields.

````markdown
## 问题陈述

[Who faces what problem, in which current situation; explain the intended observable improvement and its business value.]

## 非目标

- [明确不做什么]
- [明确不做什么]

## 方案概述

[Explain the user journey from entry to outcome. Identify actors, prerequisites/permissions, inputs and results. Cover the relevant states and exception/exit behavior; leave technical realization to Plan.]

### 行为与业务规则

[State actual conditions, limits, precedence and state transitions, using concise prose or a table. For a failure, say what the user observes, what state/data remains, and what action is allowed next. Include confirmed nonfunctional/compatibility constraints where relevant; identify unanswered material questions instead of inventing values.]

### 功能流程图

[Draw the confirmed main path and important exception/exit branches. Refer to precise written rules; do not invent a retry policy or draw file/service dependencies as business actions. Structural example only:]

```mermaid
flowchart TD
    entry([已确认的入口]) --> action[用户动作]
    action --> rule{明确的业务条件}
    rule -->|满足| result[可观察结果与状态]
    rule -->|不满足| exception[已约定的提示与后续去向]
```

### 测试边界（Seams）

- **主要 seam**: [层级和位置]
- **测试策略**: [按改动类型说明验证方式、需要补充的行为覆盖与可复用的现有测试；不按验收项预设新测试文件]

### 关键决策

| 决策点 | 选项 | 选择 | 理由 |
|-------|------|------|------|
| [决策] | A/B/C | [选择] | [理由] |

### 验收场景

[Give concrete input/precondition → action → observable outcome examples for the main path, relevant boundaries and important exceptions. Reference the rules instead of repeating them. State expected values/states or an objective check, not “works correctly” or “tests pass”. A Given/When/Then format or compact case table is sufficient. These are product acceptance facts; mutable Acceptance state stays at its single owner.]

### 端到端调用时序图

[Show the actual interaction order and observable response, including important failure paths. Use ->> for synchronous calls, -->> for returns and -) for asynchronous messages. Structural example only; replace participants/actions with grounded facts:]

```mermaid
sequenceDiagram
    participant user as 用户
    participant product as 功能责任方
    user->>product: 已确认的动作与输入
    product-->>user: 约定的结果或失败状态
```

## 模块影响

### 受影响模块
- [模块名]: [新增/修改及具体影响描述]

### 不受影响模块（明确排除）
- [模块名]: [为什么不受影响]
````

### Step 4: Save

Before presenting the Spec for confirmation, walk each important scenario through its rules, diagrams and acceptance examples. Check that another reader can determine the expected behavior without choosing missing business policy, that examples do not contradict rules, and that affected/unaffected boundaries agree. A draft may visibly retain unresolved questions; do not claim it is confirmed or unblock dependent planning until material product decisions and validation boundaries are actually resolved. Scale detail to the feature; no empty sections or invented alternatives just to fill the template.

Read `docs/agents/issue-tracker.md`; if missing, request `/flow-init`. Follow its paths/formats: locally `.scratch/<feature-slug>/spec.md` with a kebab-case feature slug derived from the requirement; remotely use the declared GitHub/GitLab tool.

Under the [ownership/navigation rules](../_agents/workflow-contract.md#归属层级与列表展示), write `Parent:` at the top: the explicitly identified Epic, or `none`. Keep the four-section body.

- **Local:** Create/update the feature INDEX and `.scratch/README.md` entry. Link the current Spec and actual artifacts only; do not create a placeholder Plan.
- **GitHub:** Use `[Spec]` and the project's type label. If an Epic is specified, establish and verify the native parent relationship. Use the configured Project when present; report unsynchronized items.

When `/flow-plan` creates one or more Plans, backlink every actual scoped reference under `Plans:`; legacy singleton `Plan:` remains readable. Keep the four-section product body, with the Plan list as navigation/provenance rather than copied approaches or approval states. Locally update only current navigation, preserving frozen versions; remotely keep one separate body per Plan.

The Spec defines product acceptance criteria. With Plans, map each implementation/acceptance subset to one owner and link each Plan's scoped acceptance entry. Keep genuinely Spec-wide checks under the approach and derive overall coverage without duplicating Plan-owned acceptance states. With no Plan, the Spec retains the acceptance area. Do not add a fifth top-level section or infer whole-Spec acceptance from child counts.

### Step 4.5: Generate HTML only when requested

Only for an affirmative Step 0 choice, follow [HTML review guidance](references/html-review.md) and use its reading-layout template. Derive the page from the saved authoritative Spec, preserve the source language, content, relationships, and version, and validate the page before presenting it. HTML generation grants no Git submission or publishing permission.

When declined, skip generation and HTML navigation entries. Preserve any existing files; if the source changed, identify an old view as stale rather than presenting it as current. A missing public hosting destination does not block the normal Spec workflow or justify a fake reading link.

### Step 5: Confirm

Present the actual Spec reference, its main behavior/rules, acceptance examples, boundaries and any unresolved questions, plus the validated HTML path/real published URL when requested. Report incomplete generation or unverified preview accurately. Opening a page is not approval; proceed after user confirmation of the saved content and applicable test boundaries.

## Outputs and next stage

Produce a reviewable product-behavior design with rules, acceptance examples, flows, seams and module boundaries, plus optional HTML. After confirmation, `/flow-plan` prepares an implementation-ready design. Its approved scope normally proceeds to `/flow-do`; `/flow-todo` is used only when separate execution records are needed.
