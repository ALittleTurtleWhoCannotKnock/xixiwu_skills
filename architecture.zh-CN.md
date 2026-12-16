# Dev Flow Skills 项目架构

[English](./architecture.md) | **简体中文**

```mermaid
flowchart TB
    subgraph DEV["01 / 开发者"]
        init["/flow-init<br/>四项配置"]
        specConfirm["确认已保存 Spec<br/>产品规则与边界"]
        checkpoint["提交确认"]
        acceptance["用户功能验收"]
    end

    subgraph MAIN["02 / 主会话（编排）"]
        grill["/flow-clarify<br/>需求澄清"]
        spec["/flow-spec<br/>规格定义 + seams"]
        plan["/flow-plan<br/>实施设计 + 适用评审"]
        tickets["/flow-todo<br/>按需独立执行记录"]
        implement["/flow-do<br/>实现验证 + Step3.5 修正"]
        verify["集成验测<br/>浏览器路径用 /flow-e2e"]
        find["/flow-status<br/>只读进度快照"]
        amend["/flow-amend<br/>已实现 spec 增量演进"]
        commit["提交<br/>按 commit-strategy"]
    end

    subgraph SUB["EX / 执行型子 agent"]
        scout["scout<br/>代码侦察 → context.md"]
        implementer["implementer<br/>实现与验证，复用已有测试"]
        simplifier["simplifier<br/>提交前清理"]
        contractwriter["contract-writer<br/>接口契约"]
        exporter["exporter<br/>会话导出"]
    end

    subgraph OUT["04 / 产出物"]
        config["docs/agents/<br/>四项配置"]
        scratch["tracker 产物<br/>Spec / Plans / Todos / API contracts<br/>本地文件或远程独立 issues"]
        code["代码 + 测试<br/>working tree"]
    end

    init --> grill
    init -.写入.-> config
    grill --> spec
    spec --> specConfirm
    specConfirm --> plan
    plan --> implement
    plan -.独立跟踪需要.-> tickets
    spec -.写入.-> scratch
    plan -.写入.-> scratch
    tickets --> implement
    implement --> verify
    verify -->|发现缺陷| implement
    verify -->|全部工程检查通过| acceptance
    acceptance -->|变更需求| amend
    amend -->|保存待审增量| specConfirm
    checkpoint --> commit

    spec -.分派.-> scout
    scout -.产出.-> scratch
    implement -.分派.-> implementer
    implementer -.产出.-> code
    verify -.通过且另获提交授权.-> simplifier
    simplifier -.报告.-> checkpoint
    implement -.涉及端点.-> contractwriter
    contractwriter -.写入.-> scratch
    find -.只读扫描.-> scratch
```

## Multica 小队协作

```mermaid
sequenceDiagram
    actor U as 用户
    participant F as 流程队长
    participant S as 规格成员
    participant P as 规划成员
    participant D as 开发成员
    participant V as 验测成员
    U->>F: 提出需求或增量修改
    F->>U: 确认完整需求摘要
    U-->>F: 同意交给规格成员
    F->>S: 委派写作并附用户答复
    S->>U: 展示已保存修订与验证范围
    U-->>S: 确认本版内容
    S-->>F: 回传修订和确认依据
    F->>P: 核对生效版本后安排规划
    P-->>F: 返回方案、评审和开工条件
    F->>D: 派发可执行 Plan 或 Todo
    D-->>F: 实现证据与剩余检查
    F->>V: 派发适用的集成验测
    V-->>F: 预期、实测及未完成项
    alt 检查未通过或未执行
        F->>F: 保留未完成状态，安排修复或补验
    else 工程通过
        F->>U: 交付证据及功能验收入口
        U-->>F: 验收意见
    end
```

每次审阅只认当前修订的用户答复。文档修改后重新展示，业务范围变更先回队长。技术评审按实际授权执行，Git 操作另行授权。

## 泳道说明

| 泳道 | 职责 |
|------|------|
| 01 / 开发者 | 发起命令、人工确认（checkpoint） |
| 02 / 主会话 | 编排：flow-clarify → flow-spec → 确认／评审后的 flow-plan → flow-do，按需 flow-todo，含 Step 3.5 修正、flow-status、flow-amend |
| EX / 执行型子 agent | 纯执行：scout（侦察）、implementer（实现与验证）、simplifier（清理）、contract-writer（契约）、exporter（导出），不提交 |
| 04 / 产出物 | 配置、tracker 中的 Spec/Plan/Todos/API contracts、本地版本索引或远程版本引用、代码与测试 |

## 关键流转

- **主流程**：flow-init → flow-clarify → flow-spec → 用户确认 Spec → 评审后的 flow-plan → flow-do；提交另走明确授权的人工 checkpoint。
- **设计与执行**：Spec 定义精确产品行为及验收场景；独立 Plan 解释实现机制、锚点与检查，再直接执行或按需使用独立 Todo。AI 遵从用户数量／分组、已有领取及实际宿主隔离。Plan 保留紧凑工程记录／轻量索引，任务明细及日志独立保存。
- **增量演进**　flow-amend 先登记待审稿。用户确认保存的修订后切换生效版本，仅更新受影响的方案和检查，保留未变范围的批准与验收。
- **分派（虚线）**：flow-spec → scout；flow-do → implementer / simplifier / contract-writer
- **版本与状态管理**：本地由 INDEX 记录当前 Spec，远程按 tracker 的版本引用及 Plan 正文 `Spec:` 核对；Todo 用 `Spec:` / `Plan:` 分别关联。默认 `ready → claimed → resolved`，搁置用 `parked`，旧 `code-complete` 只按 tracker 声明兼容。本票实现、必要工程检查、审查和必需产物通过后自动 resolved，远程同步关闭并核对状态；squash 不阻塞下游。人工功能验收集中到 Plan（无 Plan 时 Spec），提交另需用户授权，均不阻止合格待办关闭。共享定义见 `_agents/workflow-contract.md`
- **人工卡点**：simplifier 报告 → 人工确认 → 提交
- **工程与验收**：直做 Plan 的全部必需工程／集成／浏览器检查与产物通过才 Status resolved，人工验收单仍开放／待 review；按需 Todo 走工程自动关闭。任务数量或宿主回合结束不代表全范围完成与验收。

## 设计原则

- **编排与执行分离**：主会话决策，子 agent 执行
- **决策前置**：Spec/Todo/Plan 拍死决策（Spec=产品、Plan=技术、Todo=执行细节），子 agent 遇未覆盖决策即停止报告
- **产出物即输入**：本地文件或远程 Spec/Plan/Todo issues 驱动实现；远程 Plan 使用独立 issue 正文并双向关联，配置决定主存
- **方向修正闭环**：implementer 报方向错误 → Step 3.5 核实偏差 → 技术调整交方案负责人，行为变动重新确认 Spec → 条件满足后再派发（≥2 次则停，人工介入）
