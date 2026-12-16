---
name: flow-spec
description: "Use when aligned requirements need a reviewable product Spec organized by page, feature or business scenario, with observable rules, diagrams and acceptance examples."
---

# Flow Spec

Follow the target project's interaction and artifact languages from [language policy](../_agents/language-policy.md); pass both to delegates.

## When to use

- Requirements are aligned through `/flow-clarify`.
- A reviewable, traceable product document is needed.
- Collaborators need shared context.

## Core disciplines

1. Lead with the users, their goal, the change in scope and explicit exclusions. Give each actual page or coherent feature a named section in the order a reader encounters it. For a CLI, API or background process, use its operations or business scenarios.
2. Explain a behavior where the reader experiences it. Keep the triggering condition, action, visible result or state change and the next possible action together. Place supplied references and approved feedback beside the behavior they describe.
3. For a consequential product choice, record the intent, real alternatives and deciding constraint beside the affected rule. Keep material questions visible for the designated contact. Implementation mechanisms belong to `/flow-plan`.

## Workflow

### Step 0: Choose the optional HTML review

Before gathering code context or drafting, ask in the interaction language whether this invocation should also produce an HTML Spec review: “本次是否额外生成 HTML 规格阅读版？需要 / 不需要”. Reuse an explicit choice in the current request or this invocation's conversation; do not ask twice. Otherwise wait for the answer, without saving a guessed choice or generating HTML.

The choice applies only to this invocation, not a project/global default. Declining keeps the normal Spec workflow without reading the HTML generation guide or template. Accepting adds a derived reading view; the declared Markdown file or remote Spec issue remains authoritative. No separate requirements-clarification page is produced.

### Step 1: Locate the review and gather code context

Read `docs/agents/issue-tracker.md` and the [Spec review rules](../_agents/workflow-contract.md#spec-review) before writing. Request setup if the tracker is missing. Reuse an existing draft, pending question and reply. For a matching confirmation go to Step 5. For an implemented feature use the [incremental template and promotion order](../flow-amend/SKILL.md#step-4-write-the-next-spec), preserving the effective version.

Read `docs/agents/execution-mode.md`; missing means subagent by default. Respect a task override.

In subagent mode, send a read-only scout to the relevant code and save a concise `.scratch/<feature-slug>/context.md` brief with `Files Retrieved / Key Code / Architecture / Existing Seams / Start Here`.

In inline mode, the main session follows `_agents/scout.prompt.md` directly. In either mode, use `CONTEXT.md` terminology and respect existing `docs/adr/`; if absent, continue from code and discussion.

Use the scout prompt for code discovery. Use the confirmed requirement and supplied references for product behavior. Pass the brief to planning and execution as a dated code reference.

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

Cover the main external behavior. Add another boundary only for a distinct risk. Reuse confirmed boundaries. Under flow-run, include proposed checks in the saved Spec review. For standalone work confirm any outstanding boundaries, for example:

```
我建议在以下 seams 测试：
- HTTP API 层：POST /exports（现有 seam，直接复用）
- 不新增 Service 层测试（内部实现可能变化）

是否符合你的预期？
```

### Step 3: Draft the Spec

Open with a short scope paragraph. Use the actual names of the pages, features or operations as the main body headings. Within each, explain who arrives, from where, and what they can see or do. Group rules by the control, task or state they govern. For important branches, identify the exact condition, feedback, resulting data and destination. Include applicable permissions, defaults, empty or error states and behavior on return. For example, if confirmed for a notification list, opening an unread notice clears its dot and reduces the unread count by one. Reopening a read notice leaves the count unchanged.

For each operation consider the states that can change its outcome. What can the user do while waiting, on repeated input, after losing access, on timeout or on return? What is retained, written, or uncertain? Check platform differences and existing data where relevant. Include only applicable cases. Never invent thresholds, retry behavior or an error policy.

Use short paragraphs for a sequence and a small table to compare states. When material is available, a row such as **UI reference | behavior | copy or voice** keeps an interaction together. Omit unused columns and break long walkthroughs into named subsections. Place supplied screens, prototypes or attachments beside their rules with descriptive captions or links. For a shared issue, use references collaborators can open.

When a UI page or state has known layout elements and no usable visual reference, include a small wireframe beside its rules unless the user declines. In the Markdown file or issue body, use a fenced `text` block outside tables. Draw the known regions, controls and primary action with simple lines, spaces and short labels. Horizontal dividers keep mixed-width text legible across fonts. Caption the state and origin in the artifact language, e.g. “布局示意（根据需求绘制）· 已选满”. Honor agreed positions and label inferred placement as a suggestion. Reuse one sketch for states sharing a layout. For nonvisual operations, copy-only changes or a screen whose contents are still unknown, use prose and surface any open question.

Preserve approved labels, messages and spoken prompts verbatim with their trigger and channel. Keep sketch annotations distinct from visible UI copy. Check draft annotations, crossed-out text and conflicting sketches against the agreed scope. Flag unresolved details where they affect the experience. Confirm limits, defaults and platform differences before turning a mockup example into a rule.

Write shared rules once. For complex or cross-document work give important scenarios stable references, reusing existing IDs or adding short labels such as N1. A clear heading suffices for simple work. Keep references stable across amendments and use the same ones for acceptance, Plan scope and checks. Separate acceptance IDs are optional.

Include both fenced Mermaid diagrams once per journey. The business `flowchart` connects entries, decisions, exits and outcomes. The `sequenceDiagram` shows interaction and feedback among real participants. Use the same conditions and names as the feature sections. Include only established technical contracts. Add a state diagram only for complex transitions it clarifies. Follow the [diagram guide](../_agents/diagram-guide.md). For a worked example see [notification review](../_agents/examples/notifications.zh-CN.md).

This outline illustrates a new Spec. Localize the headings and repeat the named feature section only for actual areas of the requirement.

```markdown
# <功能名称>
Parent: <Epic reference or none>
Revision: <reviewed content revision>
Spec review: pending

[目标用户、使用场景、本次变化和明确不做的事。]

## <实际页面名、功能名或业务操作名>

[入口与前提。按操作或状态写具体行为和反馈。就近引用已有原型。没有参考图且已知界面要素时，在此画出文字线框。]

| 场景 | 条件与操作 | 可观察结果与去向 |
| --- | --- | --- |
| [名称或已有编号] | [触发条件及动作] | [反馈、数据变化或保留内容、后续操作] |

## 跨页面规则

[仅放多个页面共用的权限、计数、状态转换等规则。单页行为留在对应操作旁。]

## 功能流程与交互时序

[功能流程图及端到端交互时序图，使用正文已有的业务名称和分支条件。]

## 验收与影响范围

[给出典型、边界及异常情形的具体输入、动作与预期结果，关联相应页面或功能。写明约定的验证边界、可复用检查和未决项，以文字列出受影响及明确排除的模块与原因。]
```

### Step 4: Save

Walk every independent feature from entry to an observable result. Trace each important decision, exception and exit through the written rule, diagrams and a concrete acceptance example. Check inputs, feedback, retained data and next actions agree. Remove empty sections. Check references open for the intended reader. Surface unresolved choices before asking for approval.

Use `.scratch/<feature-slug>/spec.md` for the first local Spec, with a kebab-case feature slug. Remotely use the declared GitHub/GitLab tool.

Under the [ownership/navigation rules](../_agents/workflow-contract.md#归属层级与列表展示), write `Parent:` at the top with the explicitly identified Epic or `none`. Read existing Specs using their original headings and anchors. A format change alone leaves approved and historical versions in place.

- **Local:** Create/update the feature INDEX and `.scratch/README.md` entry. Link the draft under `**待审规格**` before waiting. Preserve the effective version or show `**当前版本**: none` on first intake. Link real Plans only.
- **GitHub:** Use `[Spec]` and the project's type label. If an Epic is specified, establish and verify the native parent relationship. Use the configured Project when present; report unsynchronized items.

When `/flow-plan` creates one or more Plans, backlink every actual scoped reference under `Plans:`. Legacy singleton `Plan:` remains readable. Keep the Plan list as navigation and provenance. Update only current navigation locally and keep one separate body per Plan remotely.

The Spec defines product acceptance criteria. With Plans, map each implementation/acceptance subset to one owner and link each scoped acceptance entry. Keep whole-feature checks in the Spec's acceptance area. With no Plan, the Spec retains that area. Derive coverage from actual checks and keep mutable acceptance at its owner.

### Step 4.5: Generate HTML only when requested

Only for an affirmative Step 0 choice, follow [HTML review guidance](references/html-review.md) and use its reading-layout template. Derive the page from the saved authoritative Spec, preserve the source language, content, relationships, and version, and validate the page before presenting it. HTML generation grants no Git submission or publishing permission.

When declined, skip generation and HTML navigation entries. Preserve any existing files; if the source changed, identify an old view as stale rather than presenting it as current. A missing public hosting destination does not block the normal Spec workflow or justify a fake reading link.

### Step 5: Confirm

Present the saved link, revision, main behavior or delta, acceptance examples, validation boundaries and outstanding questions. Include requested HTML and actual preview limitations. Ask the user to review this content through the designated channel. While waiting, stop dependent planning.

Apply the [shared review and promotion steps](../_agents/workflow-contract.md#spec-review) to the actual reply. After feedback present the revised candidate. In a team return the saved revision and confirmation reference once to Flow. The assigned writer updates navigation. A confirmed amendment continues at flow-amend Step 5.

## Outputs and next stage

Produce a reviewable product-behavior design with rules, acceptance examples, flows, seams and module boundaries, plus optional HTML. After confirmation, `/flow-plan` prepares an implementation-ready design. Its approved scope normally proceeds to `/flow-do`; `/flow-todo` is used only when separate execution records are needed.
