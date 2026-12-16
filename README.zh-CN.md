# Dev Flow Skills

[English](./README.md) | **简体中文**

开发流程与调试技能，跨 Pi / Codex / Claude Code 通用。

[使用手册](./TUTORIAL.zh-CN.md) · [项目架构](./architecture.zh-CN.md) · [贡献指南](./CONTRIBUTING.zh-CN.md)

默认按 **确认 Spec → 一个或多个独立 Plan → Do** 推进。AI 根据功能边界与耦合判断 Plan 数量，用户指定数量或分组优先。各 Plan 独立实现／验证；仅为独立分工／跟踪、依赖、宿主要求或用户要求创建 Todo，沿用既有任务／领取。相关工作可复用上下文和检查，每个工程 owner 仍分别核验。

[通知中心写作示例](./_agents/examples/notifications.zh-CN.md)展示了怎样从页面原型和验收场景写到技术机制、测试和交付。字段与状态见[共享约定](./_agents/workflow-contract.md#spec-review)。

> **全局纪律：绝不主动提交或推送代码。** 未经用户明确指示（"提交"/"推送"），任何阶段、任何 agent（主会话或子 agent）都把改动留在工作区。提交永远经过用户确认（人工 checkpoint）。

## 安全与信任

这些技能会让 AI agent 在你机器上执行 shell 命令、读写文件。安装前请知悉：

- **只安装来自本仓库 `main` 分支的版本**。任何 fork、镜像、转发的副本都可能被改动，不要安装。
- 本仓库的 `main` 有分支保护：所有改动必须经 PR，由维护者逐行审阅后合并。
- 拒绝任何在 PR 中加入「下载并执行远程脚本」「修改流程说明以外的系统配置」「读取并外传本地凭据」的改动。
- 安装脚本 `install.sh` 会写入目标 CLI 的配置目录。执行 `--dry-run` 可以先看清它准备改什么。

发现问题请开 issue，不要直接提 PR 修改他人机器的默认行为。

## 安装与更新

安装和更新前先审阅本仓库 `main` 分支的源码，再通过本地 `install.sh` 统一安装。首次获取源码的步骤见下方[从源码安装](#从源码安装cli)。

### Multica：一个包加一个角色

Multica 的工作区技能与运行时本地技能是两套安装位置。在已登录、选对工作区的 Multica CLI 环境中，进入本仓库运行：

```bash
# 先预览；用实际 agent ID，不按名称猜测
./install.sh multica --agent-id <agent-id> --role flow --dry-run

# 导入单个 dev-flow 技能包、追加绑定，并写入流程角色指令
./install.sh multica --agent-id <agent-id> --role flow
```

默认从当前 CLI 工作区读取；目标在另一个工作区时，显式加 `--workspace-id <workspace-id>`。读取后核对智能体所属工作区并将后续调用绑定到它，不修改默认工作区。需要覆盖自己以前导入的同名包时，显式加 `--on-conflict overwrite`；默认冲突即停止。只想导入技能可省略 `--agent-id` 和 `--role`，但这不会配置角色。

统一包由原有 `flow-*`、共享规则、资源和角色文档确定性生成，不修改维护源码；内部入口重命名为普通文档，以适应会丢弃嵌套 `SKILL.md` 的宿主。只需一个 `dev-flow` 工作区 Skill，阶段内容仍按需读取。手动导入前，在仓库根目录生成并核对归档。

```bash
python3 -B adapters/package_bundle.py
python3 -B adapters/package_bundle.py --check
```

`--check` 只读比对 `dist/dev-flow.skill` 的完整资源列表和内容，成功时输出 `bundle-manifest.json` 的 `revision`。资源变化会产生新的内容版本。自定义路径时两条命令都加相同的 `--output`。核对通过后再选择该文件导入。安装器每次从当前源码临时构建。

角色可选 `flow`、`requirements`、`planning`、`development`、`verification`，对应[流程](./roles/flow.md)、[规格编写](./roles/requirements.md)、[方案](./roles/planning.md)、[开发](./roles/development.md)、[测试](./roles/verification.md)。这些持久角色指令使用中文，阶段 Skill 的内部文档和项目业务产物语言设置保持独立。流程角色与用户澄清需求、派发工作并核对结果。安装器保留角色标记外的已有指令，修改前备份，只更新角色指令并追加技能绑定，不改模型、运行时、Access、环境变量或工具权限。重复安装会更新同一个角色区块；如既有自定义指令与新角色冲突，需自行整理这些自定义要求。

**描述、Skill 和权限各有用途。** Multica 的“描述”仅展示，“指令”才逐次注入；只挂 Skill 不能把一个编程运行时变成只读协调器。角色指令是行为边界，真正限制文件写入、命令或网络需要由宿主/运行时/操作系统实施；Multica 的 Access 控制谁能调用智能体，不是其工具权限。不要把角色自述或提示词遵守当作权限隔离验证。参见 [Multica 官方角色说明](https://github.com/multica-ai/multica/blob/3c5c8b245359b9b8e913a47f97211f2a3426f149/apps/docs/content/docs/agents-create.zh.mdx)和[运行时安全模型](https://github.com/multica-ai/multica/blob/3c5c8b245359b9b8e913a47f97211f2a3426f149/apps/docs/content/docs/security-model.zh.mdx)。

工作区包是导入时的快照，更新本地源码不会自动更新 Multica 数据库中的包；需再次导入。安装器追加绑定以保留其他能力，不会自动删除旧 `flow-run`/`flow-status` 或继承的本地 Skill；确认统一包工作后可在界面停用旧绑定。

### 从源码安装（CLI）

需要 Bash 和 Python 3.9+。将仓库放在长期保留的独立目录中，再选择目标 CLI：

```bash
git clone https://github.com/ALittleTurtleWhoCannotKnock/xixiwu_skills.git
cd xixiwu_skills
```

审阅 `install.sh`、`adapters/` 及准备安装的技能内容，确认后先预览，再执行本地安装：

```bash
./install.sh all --dry-run
./install.sh all

# 也可以只安装一个 CLI
./install.sh pi
./install.sh claude-code
./install.sh codex
```

同一个入口用于首次安装和后续更新。更新时，在原始仓库目录中执行：

```bash
git fetch origin main
git diff HEAD..origin/main
```

审阅待更新内容后，再更新源码、预览并安装：

```bash
git pull --ff-only
./install.sh all --dry-run
./install.sh all
```

安装器把各技能和 `_agents/` 链接到这份仓库；Pi / Claude Code 的 agent 文件由适配器生成。保留仓库的位置，以免软链接失效；源仓库放在技能扫描目录里时，先移到独立目录。

| 目标 | 技能与共享文件 | 生成的 agent |
|------|----------------|--------------|
| `pi` | `~/.pi/agent/skills/` | `~/.pi/agent/agents/` |
| `claude-code` | `~/.claude/skills/` | `~/.claude/agents/` |
| `codex` | `~/.agents/skills/` | 分派时读取共享 prompt |

Codex 和 Claude Code 的本地技能目录支持软链接，见 [OpenAI 官方说明](https://learn.chatgpt.com/docs/build-skills)和 [Claude Code 官方说明](https://code.claude.com/docs/en/skills#choose-where-skills-load)。Pi 的技能发现规则见 [Pi 官方说明](https://pi.dev/docs/latest/skills)。

更新时，已有 agent 的 YAML frontmatter（模型、工具列表及其他自定义字段）原样保留，仅更新正文；新 agent 默认不绑定模型。在目标项目运行 `/flow-init`，由用户选择基础模型，或安装时用 `--project-root /path/to/project` 为新 Pi agent 读取该项目已有的选择。已有 agent 的配置优先保留，项目的 tracker、执行模式与模型文件不由安装器改写。

同名旧目录、旧软链接和待更新的 agent 会先迁到 `~/.local/share/dev-flow-skills/backups/<时间戳>/`，保留原目录结构；备份位于技能扫描目录之外。旧的整包技能副本及 Codex 旧目录 `~/.codex/skills/` 中的同名项也会迁出，避免继续加载旧版本；其他技能和 CC Switch 的源文件保留。需要恢复时，用备份中的原路径替换对应安装项。重复运行且内容未变时不产生备份。

技能命令统一为 `flow-*`。从旧版更新时，安装器会备份并迁出指向本仓库的旧名称链接、技能声明匹配的旧副本和旧整包目录，再安装新名称；同名个人技能保留。新会话使用下表中的命令，现有项目配置、待办字段与业务产物路径保持原样。

可用 `--home /tmp/dev-flow-home` 指定另一套用户目录进行隔离验证。安装完成后重新打开 CLI 会话；使用 CC Switch 等管理器时，将这份仓库作为后续来源，避免再次同步旧副本。

## 主流程

可通过 [`/flow-run`](./flow-run/SKILL.md) 交给 Bot／主 agent 总编排：从需求准备 Spec，与你确认后，自动规划 Plan、按需拆分 Todo、实现并执行适用的本地浏览器验测。它复用下列技能，保留单独调用时的交互；技术方案和拆分按任务授权自动决策，人工功能验收及 Git／部署仍分别处理。重启后读取实际产物与小型续跑记录恢复，Bot 的唤醒与会话保存由宿主负责。接入说明见[Bot 配置](./flow-run/references/bot-setup.md)。

使用本仓库的 Multica 小队时，新需求直接找流程队长。你确认需求摘要后，队长派规格成员撰写 Spec。规格成员把保存的版本发给你审阅，根据反馈修订。你确认这一版后，它将结果交回队长，由队长安排方案、开发与验测，最后给你一份交付报告。只支持单一沟通渠道的团队仍可由流程 Agent 转达。见[通用协作协议](./flow-run/references/team-mode.md)和 [Multica 交接说明](./flow-run/references/multica.md#requirements-intake-and-spec-handoff)。

流程 Agent 可直接维护有证据支持的流程状态、确认记录与导航链接。Todo 按工作量、上下文、依赖和改动范围分组：小且相关的票可同会话完成并复用验证，独立组在宿主与目录隔离允许时分会话并行；每票仍按实际覆盖与工程结果分别判定完成。阶段 Skill 的业务规则保持不变。

```
/flow-init       流程初始化（每个仓库首次配置，缺项可单独补齐）
    ↓
/flow-clarify    需求澄清
    ↓
/flow-spec       保存待审修订，用户确认正文和验证边界后生效
    ↓
/flow-plan       可直接开发的实施设计，经适用评审批准
    ↓
/flow-do         直接实现与验证 Plan

按需使用 /flow-todo 创建独立执行记录。

已实现功能有变动 → /flow-amend（登记增量待审稿 → 用户确认 → 切换生效版本 → 更新受影响的方案）
```

## 辅助技能

```
/flow-amend
    已实现 spec 的需求变动：只澄清变动部分，深度判断（增量 vs 重做），
    保留生效版直至用户确认新修订，再准备直做或所需的独立任务

/flow-debug
    系统化调试：反馈循环 → 最小化 → 假设 → 插桩 → 修复 → 回归测试

/flow-export
    导出当前会话的原始聊天记录为 Markdown（支持 Claude Code / Codex / Pi / Cursor）

/flow-api
    后端 Plan 或 Todo 产出脱敏的接口契约片段，供前端 agent 联调（Node.js 无自动文档场景）
```

## 技能列表

| 阶段 | 命令 | 功能 | 可分派子 agent |
|------|------|------|---------------|
| 总编排 | `/flow-run` | Spec 人工确认后自动规划、拆分、实现、验测与续跑 | 主 agent 编排，执行遵循项目模式 |
| 0. 流程初始化 | `/flow-init` | 探测 tracker 类型，生成声明（每仓库首次配置） | — |
| 1. 需求澄清 | `/flow-clarify` | 追问对齐需求，维护 CONTEXT.md | 交互型，留主会话 |
| 2. 规格定义 | `/flow-spec` | 按页面、功能或业务操作写清需求，配上流程、时序和验收示例 | 交互型，留主会话 |
| 2.5 方案规划 | `/flow-plan` | 有依据的实现机制、改动锚点与工程检查，批准后选择直做或按需任务 | 交互型，留主会话 |
| 按需执行记录 | `/flow-todo` | 为独立分工、依赖或跟踪创建有界任务，引用真实设计 | 交互型，留主会话 |
| 4. 实现与验证 | `/flow-do` | 执行已批准的直做 Plan 或真实 Todo，复用适用检查并 review | ✅ `implementer`（已分配范围） |
| 辅助 | `/flow-status` | 只读聚合当前 feature/阶段/待办状态/阻塞项/下一步 | 主会话解析，scout 可做文件发现 |
| 辅助 | `/flow-amend` | 已实现 spec 的需求变动（增量演进 + 深度判断闸门） | 交互型，留主会话 |
| 辅助 | `/flow-simplify` | 提交前清理代码（复用/质量/效率） | ✅ `simplifier` |
| 辅助 | `/flow-debug` | 系统化调试循环 | 交互型，留主会话 |
| 辅助 | `/flow-e2e` | 本地启动并实际操作浏览器验测；明确要求时沉淀回归用例 | 按 execution-mode 执行，执行者需有浏览器能力 |
| 辅助 | `/flow-export` | 导出会话原始记录为 Markdown | ✅ `exporter` |
| 辅助 | `/flow-api` | 按直做 Plan 或 Todo 产出脱敏接口契约 | ✅ `contract-writer` |

**Tracker 产物：** Spec 可关联一个或多个 Plan，Spec 使用 `Plans:` 列真实引用／范围；旧单 `Plan:`、`plan.md` 继续兼容。新本地同级方案用 `plans/<scope>.md`，远程每个 Plan 是独立 issue，分别维护 Scope、批准、验收和自己的 Todos。`P1/P2` 只是一份 Plan 内的包编号，不代表多份 Plan。/flow-amend 就地更新受影响的方案，保留未变范围，不创建 plan-vN。见[共享约定](./_agents/workflow-contract.md#Spec与多个Plan)。

**设计质量与执行归属：** Spec 写明角色、精确业务规则／状态、主／异常行为和可观察验收场景；Plan 说明有代码依据的职责、数据／接口如何形成结果、关键机制及本范围工程检查，不能只列组件。按真实复杂度展开，不为无关主题凑字段。

每份 Plan 记录 `Execution: direct` 或 `Execution: todos`。直做由 Plan 保存工程 `Status`、阻塞和紧凑当前证据；Todo 模式由各任务保存，Plan 只保留轻量索引。直做 Plan 的全部必需工程／集成／浏览器检查通过才 resolved，其人工验收单仍开放／待 review 直至真实用户验收。技术批准、工程完成、Acceptance 分别记录，零 Todo 不代表完成。见[执行归属约定](./_agents/workflow-contract.md#Plan直做与可选Todo)。

**可选 HTML 规格阅读版：** `/flow-spec` 开始时确认本次是否需要额外生成 HTML；请求中已明确选择时直接沿用，否则等待回答。选择只对本次有效：需要时按统一的阅读布局生成，不需要时保持原有规格流程。正文仍保存在 Markdown 或 Spec issue，HTML 是带来源、版本和生成时间的阅读快照，不单独生成需求澄清页。GitHub 正文保留可读内容，只有已有授权发布渠道且验证可访问时才添加在线阅读链接；没有托管时交付本地文件，不自动提交或部署。详见[HTML 阅读版约定](./flow-spec/references/html-review.md)。

## 层级与进度入口

新待办统一使用 `[Todo]` 标题前缀，GitHub 类型标签默认为 `todo`；本地标题、Plan 清单、INDEX 与进度报告也使用 Todo/待办。旧 `[Ticket]` / `ticket` 仍可识别和复用，不因更名重复建单，也不批量改写历史标题或标签。

产物归属为 **Spec → Plans（1:N）→ 可选 Todos**，直做时止于 Plan；已有 Epic 时在 Spec 上方关联。每份 Plan 明确 Scope；每张 Todo 的 Parent／Plan 指向唯一实际方案及其已有设计分组（如适用），Spec 记录适用版本，Blocked by 记录票内执行依赖。不同 Plan 不能靠新的跨方案硬依赖串起来冒充独立；不能满足用户数量与独立性时说明冲突后询问，不造空壳或擅改数量。

| 模式 | 层级与列表 |
|------|------------|
| GitHub | 建立原生 parent/sub-issue 关系；标题与类型标签区分 Spec / Plan / Todo；已配置的 Projects 表格可打开 View → Show hierarchy |
| 本地 Markdown | `.scratch/README.md` 列出 feature 入口；每个 feature 的 `INDEX.md` 提供当前规格、现行 Plan、待办层级链接与演进记录；`/flow-status` 读取源文件展示带状态的树形快照 |
| GitLab | 保留相同逻辑字段，按实际平台能力同步原生关系；不支持的展示如实说明 |

本地仍每票一个文件，编号在 feature 内连续。旧 plan.md 不搬迁；多方案示例：

```text
.scratch/
├── README.md                 # feature 入口清单
└── export/
    ├── INDEX.md              # 当前规格、Plan 与待办的可点击层级
    ├── spec.md               # 历史规格保留
    ├── spec-v2.md            # 当前规格（由 INDEX 指向）
    ├── plans/
    │   ├── import.md         # 独立范围，就地更新
    │   └── export.md         # 独立范围，就地更新
    └── issues/
        ├── 01-csv.md         # Spec v1 的历史票
        └── 04-json.md        # Spec v2 的当前票
```

INDEX 用 `**当前版本**` 链接生效规格，首次待审时为 `none`，用 `**待审规格**` 链接草稿。实际审阅依据保存在 Spec 与用户答复中。INDEX 只维护导航、版本与演进，不复制方案正文、待办状态或批准记录。创建/更新产物时同步关联；只读 `/flow-status` 发现缺失、冲突或失效链接时报告，不代改。Projects 是可选入口，父子进度不代表 Plan 已批准或业务已验收。细则见[归属层级与列表展示](./_agents/workflow-contract.md#归属层级与列表展示)。

## 执行型子 agent

执行型技能可分派给独立子 agent 执行（输入明确 → 跑完 → 写文件 → 报告，无需中途人机交互）。

**单一 prompt 源 + 各工具适配层：**

```
_agents/                # 工具无关的 system prompt（改 prompt 改这里）
├── exporter.prompt.md
├── simplifier.prompt.md
├── contract-writer.prompt.md
├── implementer.prompt.md
├── scout.prompt.md
└── diagram-guide.md      # 图示规范（mermaid），非独立 agent

adapters/               # 工具适配（thinking / 工具白名单）
├── build.sh            # 一键生成各工具 agent 文件：./adapters/build.sh all
└── codex/README.md
```

| Agent | 职责 | thinking | 自治度 |
|-------|------|----------|--------|
| `exporter` | 会话格式转换 | low | 完全自治 |
| `simplifier` | 提交前代码清理 | medium | 完全自治，不提交 |
| `contract-writer` | 接口契约提取 | medium | 完全自治 |
| `implementer` | 已分配直做 Plan 或 Todo 的实现与验证 | high | 完全自治，不提交/不跑 /flow-simplify |
| `scout` | 代码侦察 → context.md | low | 完全自治 |

**设计原则：**
- **决策前置**：spec/待办/plan 阶段已拍死所有决策（spec=产品、plan=技术、待办=执行细节），执行型 agent 遇到未覆盖的决策就停止并报告，绝不猜测或扩大范围。因此它们不依赖"中途回问主 agent"的通道，能跨 Pi / Claude Code / Codex 统一
- **边界清晰**：子 agent 都不 commit、不跑 /flow-simplify（那是主 agent 在提交节点、经人工 checkpoint 后做的）
- **按 owner 完成工程**：领取真实直做 Plan 或 Todo，全部必需检查、review 和交付物通过才 resolved。Todo 同步原生关闭；直做 Plan 仍保留开放的人工验收单，必需验证未完时工程保持未完成。Acceptance 与 Git 授权单独处理，flow-status 读取实际 owner；旧 code-complete 按声明兼容。详见[状态约定](./_agents/workflow-contract.md#状态与依赖)
- **小改动入口**：单票小改动可明确省略 spec/plan，必要决策、测试边界与验收写在待办中；下游按该约定执行
- **测试组织**：优先复用测试文件和 fixtures，同类输入参数化；业务/bug 使用行为测试，纯重构做前后回归，文档/配置/样式采用适用检查。必要验证仍须通过，不按待办批量生成 test 文件。规则见[共享验证约定](./_agents/workflow-contract.md#验证方式与测试组织)
- **进度查询**：`/flow-status` 只读聚合状态，不修改任何状态；scout 只负责复杂目录发现，状态判断由主会话完成
- **单独调用时交互型留主会话**：`/flow-clarify` / `/flow-debug` / `/flow-spec` / `/flow-plan` / `/flow-todo` 需要与你来回对话，不适合隔离

**单独生成 agent 文件（底层适配器）：** 常规安装与更新使用根目录的 `install.sh`，以保留已有 agent 配置。`build.sh` 按模板完整生成文件：
```bash
./adapters/build.sh all --project-root /path/to/project

# 预览生成结果，写入独立目录
./adapters/build.sh all --project-root /path/to/project --output-dir /tmp/dev-flow-preview
```

**基础模型由使用者在初始化时选择：** `/flow-init` 引导用户从当前工具实际可用的模型中选择，或明确选择 `inherit`，保存到 `docs/agents/execution-mode.md`。通用模板不写死模型名或供应商。

Pi 构建时的优先级为 `DEV_FLOW_MODEL` 临时覆盖 > 目标项目的“基础模型”；没有显式配置时省略 `model` 字段，交给工具自身的默认规则，不提供内置模型。其他工具分派时按各自支持的格式使用项目选择。

`--project-root` 明确指定配置所属项目，省略时固定使用技能库根目录，不随启动目录改变。

`--output-dir` 将 Pi/Claude Code 文件分别生成到指定目录的 `pi/`、`claude-code/` 中，供预览和隔离测试；省略时写入对应工具的用户级 agents 目录。`codex` 目标仅显示使用说明，不写文件。

**是否派子 agent 是可配置的：** 初始化时（`/flow-init`）会询问你的默认执行模式，存入 `docs/agents/execution-mode.md`：
- `subagent`（默认推荐）→ 执行型技能分派给独立子 agent
- `inline` → 主会话直接执行（参照同一份 `_agents/*.prompt.md`）

无论选哪个，**单次执行时都可临时覆盖**（如"这张小待办别派了"）。执行逻辑的单一事实源是 `_agents/*.prompt.md`，两种模式只是执行主体不同。

**交互语言和业务产物语言也由初始化确认：** `/flow-init` 分别确认两项，保存到目标项目的 `docs/agents/language.md`，例如中文交流、英文编写 Spec/Plan/Todos。示例不代表模板默认：

```markdown
# Workflow language
interaction_language: zh-CN
artifact_language: en
```

单次明确指定语言时，只覆盖该次任务的对应项，不改项目默认。旧项目重跑初始化可只补语言，保留 tracker、提交策略、执行模式和基础模型；未确认时不保存推测值。普通任务遇到缺失配置可暂沿会话/既有产物语言，不因缺语言文件而中断，也不代用户初始化。

各技能及生成的执行代理遵循[轻量语言约定](./_agents/language-policy.md)：内部指令语言与用户输出语言分开，产物标题、说明和图标签按配置，协议字段、状态值、引用、代码/API 标识与原始会话保持原样；语言默认变更不批量重译历史文档。分派时传递两项设置和目标项目，不把某项目偏好写死在全局 agent 中。

## 打包给其他团队/仓库使用

分发完整仓库或压缩包，接收方放在长期保留的独立目录，再使用相同安装入口：

```bash
cd /path/to/xixiwu_skills
./install.sh all
```

使用者在自己的项目运行 `/flow-init` 完成 tracker、提交策略、执行模式、基础模型及语言选择；分发模板时无需预填模型或语言偏好。ZIP 用户更新时，将完整新版仓库放到相同位置后重跑 `install.sh`。

## 图示（功能流程图 / 架构图 / 时序图 / 泳道图）

流程中的关键节点会生成 **Mermaid 图**（提炼自 archify 的语义契约）。Mermaid 源码是纯文本、可进 git diff，且 GitHub/飞书/VS Code 会原生渲染成图 —— agent 读时是结构化文本，人看时是图。规范见 `_agents/diagram-guide.md`。

**两种图型按场景选：**

| 场景 | 图型 | 用途 |
|------|------|------|
| 阶段流程、判断分支、循环、泳道分组 | `flowchart` | 项目架构图、feature 流程 |
| 调用时序、同步/异步、返回、安全边界 | `sequenceDiagram` | spec 的端到端调用流 |

- **项目架构图**：`/flow-init` 时生成到 `.scratch/architecture.md`（已有代码的仓库），`flowchart` + `subgraph` 泳道，帮 agent 快速理解项目。示例见本仓库的 [`architecture.zh-CN.md`](./architecture.zh-CN.md)
- 规格的**功能流程图**用 `flowchart` 串起各页面或功能的入口、动作、条件分支和结果。模块影响用文字清单记录。
- **端到端时序图**：嵌入 spec，`sequenceDiagram` 用 `->>`（同步）/`-->>`（返回）/`-)`（异步）

**设计原则：变体即语义。** 图型、箭头、判断节点承载含义而非装饰；标签是语义数据，不为排版删除。

## 使用方式

1. 运行 `./install.sh <pi|claude-code|codex|all>` 安装技能与适配文件
2. **新仓库先运行 `/flow-init`**，确定 tracker、提交策略、执行模式/基础模型，并确认交互与产物语言
3. 主流程按阶段顺序使用 `/命令` 触发；执行型阶段按 execution-mode 派子 agent 或主会话执行
4. 遇到难调 bug 时使用 `/flow-debug`
5. 直做 Plan 或 Todo 的后端工作完成且涉及对外端点时，用 `/flow-api` 产出契约给前端

## 文件结构

```
dev-flow-skills/
├── README.md                 # 英文项目说明
├── README.zh-CN.md           # 中文项目说明
├── install.sh                # 统一安装和更新入口
├── TUTORIAL.md               # 英文使用手册
├── TUTORIAL.zh-CN.md          # 中文使用手册
├── architecture.md           # 英文项目架构（Mermaid）
├── architecture.zh-CN.md     # 中文项目架构（Mermaid）
├── CONTRIBUTING.md           # 英文贡献指南
├── CONTRIBUTING.zh-CN.md     # 中文贡献指南
├── _agents/                  # 执行型子 agent 的 prompt 源
│   ├── README.md
│   ├── workflow-contract.md  # 共享字段、状态和简化流程
│   ├── language-policy.md    # 项目交互与产物语言约定，所有角色共用
│   ├── diagram-guide.md      # 图示规范（非 agent）
│   ├── exporter.prompt.md
│   ├── simplifier.prompt.md
│   ├── contract-writer.prompt.md
│   ├── implementer.prompt.md
│   └── scout.prompt.md
├── adapters/                 # 跨工具适配
│   ├── build.sh
│   ├── install.py            # 安装、备份与 agent 配置保留
│   ├── package_bundle.py     # 从模块化源码构建一个 dev-flow.skill
│   ├── multica.py            # 工作区包导入、追加绑定及托管角色指令
│   └── codex/README.md
├── roles/                    # 五种中文持久角色指令，不替代宿主工具权限
├── tests/                    # 适配脚本检查与流程场景
├── flow-run/
│   ├── SKILL.md
│   └── references/bot-setup.md
├── flow-init/
│   └── SKILL.md
├── flow-clarify/
│   └── SKILL.md
├── flow-spec/
│   └── SKILL.md
├── flow-plan/
│   └── SKILL.md
├── flow-todo/
│   └── SKILL.md
├── flow-do/
│   └── SKILL.md
├── flow-status/
│   └── SKILL.md
├── flow-amend/
│   └── SKILL.md
├── flow-debug/
│   └── SKILL.md
├── flow-e2e/
│   └── SKILL.md
├── flow-simplify/
│   └── SKILL.md
├── flow-export/
│   └── SKILL.md
└── flow-api/
    └── SKILL.md
```

## 验证

```bash
bash -n install.sh
bash -n adapters/build.sh
python3 -B -m unittest discover -s tests -p 'test_*.py' -v
```

自动测试使用临时目录与临时 HOME 验证生成与安装：目标参数、模型优先级、语言约定附带但不绑定项目选择、首次安装、重复更新、旧副本迁移、备份、配置保留、预览及源仓库保护，不写真实用户级目录。用[临时项目走查](./tests/workflow-scenarios.md#review-case)验证实际生成的草稿、版本切换和必需检查。更多行为场景见 [`tests/workflow-scenarios.md`](./tests/workflow-scenarios.md)，不以关键词检查代替实际执行。
