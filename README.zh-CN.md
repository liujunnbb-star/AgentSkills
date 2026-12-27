# AgentSkills · 面向科研与 AI Agent 工程的确定性开源 Skill 组合

[![Verify Hub](https://github.com/liujunnbb-star/AgentSkills/actions/workflows/verify.yml/badge.svg)](https://github.com/liujunnbb-star/AgentSkills/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

[English](README.md) · 中文 · [在线交互目录站](https://liujunnbb-star.github.io/AgentSkills/)

**38 个开源智能体 Skill：全部内置离线、零第三方运行时依赖的 Python 确定性检查器、合成演示数据，累计 753 项自动化测试。**

这组项目不是空泛的提示词模板，而是把高频、易出错的科研与工程检查做成确定性脚本内核（统一退出码 + JSON / 离线 HTML / CSV / Markdown / SARIF 报告），再通过规范化的 `SKILL.md` 工作流交给 Codex、Claude Code 等智能体调用——让工具负责严谨计算与扫描，让模型负责解读与协助修改。

> 同作者旗舰独立开源项目与可复用 GitHub Actions：
> - **[ConsentDiff v0.5.1](https://github.com/liujunnbb-star/ConsentDiff)**（[在线离线工作台](https://liujunnbb-star.github.io/ConsentDiff/)）—— 审计 Agent 工具调用是否偏离用户最新确认（含 OpenAI/Anthropic/MCP 适配器、`--markdown`、GitHub Action 与 `$consent-diff`）。
> - **[PatchFence v0.3.0](https://github.com/liujunnbb-star/PatchFence)**（[在线离线工作台](https://liujunnbb-star.github.io/PatchFence/)）—— 审计 AI 编程 Agent 代码补丁是否越界改文件、篡改 CI、删测试断言/加 skip 或混入密钥（含 SARIF 2.1.0、`pre-commit` 钩子、GitHub Action 与 `$patch-fence`）。
> - **[PaperGate v0.1.0](https://github.com/liujunnbb-star/PaperGate)**（[在线离线工作台](https://liujunnbb-star.github.io/PaperGate/)）—— 学术论文 LaTeX 投稿前离线总检门禁（双盲匿名、引用、CSV 表格对账、图片、占位符、SARIF 2.1.0、GitHub Action 与 `$paper-gate`）。
> - **[SkillLint v0.2.0](https://github.com/liujunnbb-star/SkillLint)** —— Agent Skill 单仓体检、`sweep` 整目录批量巡检与可复用 GitHub Action。

---

## 一键安装

支持按单个名称、按场景分类或全套 38 个一键安装到 Codex（`~/.codex/skills` / `$CODEX_HOME/skills`）或 Claude Code（`~/.claude/skills` / `.claude/skills`）：

**Linux / macOS：**

```sh
git clone https://github.com/liujunnbb-star/AgentSkills.git
cd AgentSkills

# 查看全部 38 个 Skill 分类清单
bash scripts/install.sh --list

# 安装「AI Agent 安全、评测与运维」整套 6 个 Skill 到 Codex
bash scripts/install.sh --category agent-engineering

# 按需安装指定 Skill 到 Claude Code
bash scripts/install.sh blind-check table-forge prompt-diff mcp-audit --agent claude
```

**Windows (PowerShell)：**

```powershell
git clone https://github.com/liujunnbb-star/AgentSkills.git
cd AgentSkills

.\scripts\install.ps1 -List
.\scripts\install.ps1 -Category agent-engineering
.\scripts\install.ps1 -Skills blind-check,table-forge,prompt-diff,mcp-audit -Agent claude
```

附加参数：`--dry-run`（`-DryRun`）仅预览不写盘，`--force`（`-Force`）覆盖更新已有目录，`--target <dir>` 指定任意自定义 Skill 目录。

---

## 推荐组合工作流

- **AI Agent 上线与评测六连检**：
  `MCPAudit` → `PatchFence` → `ConsentDiff` → `PromptDiff` → `CostGuard` → `TraceSlice`
- **开源项目发版卫生四连检**：
  `ConfigDiff` → `DocSync` → `ReleaseCheck` → `ReproCheck`
- **顶会/顶刊双盲投稿前五连检**：
  `PaperMetric` → `TableForge` → `CiteGuard` → `FigureLedger` → `BlindCheck`
- **科研代码开源与复现交接前五连检**：
  `LeakGuard` → `RunLens` → `RunLedger` → `EnvAudit` → `ReproCheck`
- **基金本子 / 学位开题冲刺工作流**：
  `LitMatrix` → `AblationPlan` → `GrantCheck` → `ClaimShield` → `PlainTalk`

---

## 全量清单（38 个 Skill · 753 项测试）

### 1. AI Agent 安全、评测与运维（`--category agent-engineering`）

| Skill | 仓库 | 解决的核心问题 | 测试数 |
|---|---|---|---:|
| `$consent-diff` | [ConsentDiff](https://github.com/liujunnbb-star/ConsentDiff) | 离线 Agent 动作轨迹对比（`--markdown`/`--html`）、OpenAI/Anthropic/MCP 适配器、LangGraph、GitHub Action 与双语基准 | 233 |
| `$patch-fence` | [PatchFence](https://github.com/liujunnbb-star/PatchFence) | 离线 Unified Diff 范围护栏（SARIF 2.1.0、`--staged`、`pre-commit`、预设与 GitHub Action） | 37 |
| `$prompt-diff` | [PromptDiff](https://github.com/liujunnbb-star/PromptDiff) | 按样本 ID 配对比较基线与候选 Prompt 评测集，定位暗中退步、结构化格式破坏与延迟/成本飙升 | 12 |
| `$mcp-audit` | [MCPAudit](https://github.com/liujunnbb-star/MCPAudit) | 静态审计 MCP `mcpServers` 配置与工具 Schema：无确认边界高危工具、重名冲突、开放字段与明文密钥 | 12 |
| `$trace-slice` | [TraceSlice](https://github.com/liujunnbb-star/TraceSlice) | 按首个失败步骤裁剪 Agent 轨迹最小复现窗口，截断超长载荷并脱敏邮箱、IP、凭证与本机路径 | 12 |
| `$cost-guard` | [CostGuard](https://github.com/liujunnbb-star/CostGuard) | 离线核算 LLM/Agent Token 费用：预算超支、未定价模型、单次死循环失控、离群消耗、缓存命中率与失败浪费 | 12 |

### 2. 论文写作与投稿审核（`--category manuscript`）

| Skill | 仓库 | 解决的核心问题 | 测试数 |
|---|---|---|---:|
| `$paper-gate` | [PaperGate](https://github.com/liujunnbb-star/PaperGate) | 学术论文 LaTeX 投稿前离线总检门禁（双盲匿名、引用、CSV 表格对账、图片、SARIF 2.1.0 与 GitHub Action） | 18 |
| `$paper-metric-audit` | [PaperMetric](https://github.com/liujunnbb-star/PaperMetric) | 对照实验 CSV/JSON 复算论文表格、正文、摘要与译稿中的数字和提升率差异 | 12 |
| `$cite-guard` | [CiteGuard](https://github.com/liujunnbb-star/CiteGuard) | 审计 LaTeX 引用与 BibTeX：未定义键、重复条目、未使用文献、缺失字段与年份/页码问题 | 17 |
| `$table-forge` | [TableForge](https://github.com/liujunnbb-star/TableForge) | 从 CSV 生成规范 booktabs 三线表，审计已有表的 `↑`/`↓` 加粗与次优下划线错误、小数位和源数据偏差 | 12 |
| `$blind-check` | [BlindCheck](https://github.com/liujunnbb-star/BlindCheck) | 双盲投稿匿名化审计：终稿宏开关、作者机构块、姓名/单位/基金号、个人链接、本机路径与第一人称自引 | 14 |
| `$figure-ledger` | [FigureLedger](https://github.com/liujunnbb-star/FigureLedger) | 生成图表台账，审计缺失图注、未引用图片、缺少绘图脚本、过期图片与重名冲突 | 11 |
| `$claim-shield` | [ClaimShield](https://github.com/liujunnbb-star/ClaimShield) | 防御性学术写作：过度声称、无统计支撑的因果/显著措辞、模糊数量词、缺失局限性与证据台账 | 14 |
| `$rebuttal` | [Rebuttal](https://github.com/liujunnbb-star/Rebuttal) | 审稿意见与回复映射、漏答/占位符/缺证据审计与回复信 Markdown 导出 | 15 |

### 3. 实验统计、数据与环境复现（`--category experiments`）

| Skill | 仓库 | 解决的核心问题 | 测试数 |
|---|---|---|---:|
| `$run-lens` | [RunLens](https://github.com/liujunnbb-star/RunLens) | 多随机种子聚合、均值/标准差/95% CI、配对比较、异常种子识别与论文提升声明核对 | 16 |
| `$ablation-plan` | [AblationPlan](https://github.com/liujunnbb-star/AblationPlan) | 将论文主张、因子、种子与算力预算展开成全因子实验矩阵并检查主张覆盖率 | 12 |
| `$data-card` | [DataCard](https://github.com/liujunnbb-star/DataCard) | 离线画像 CSV/JSON 数据集，检查模式、缺失、不平衡、PII 与文档缺口并生成数据卡 | 13 |
| `$dataset-diff` | [DatasetDiff](https://github.com/liujunnbb-star/DatasetDiff) | 离线对比 CSV/JSONL 数据集版本：删列、类型漂移、重复 ID、缺失率飙升、类别消失与分布偏移 | 12 |
| `$leak-guard` | [LeakGuard](https://github.com/liujunnbb-star/LeakGuard) | 检测训练/测试集重复行、共享 ID、归一化文本重叠与实体分组泄漏 | 11 |
| `$run-ledger` | [RunLedger](https://github.com/liujunnbb-star/RunLedger) | 审计实验运行记录的 commit、seed、数据集、配置、指标与时间戳完整性 | 11 |
| `$log-triage` | [LogTriage](https://github.com/liujunnbb-star/LogTriage) | 提取长训练日志中的失败堆栈、归一化聚类并给出原因分类与排障摘要 | 11 |
| `$repro-check` | [ReproCheck](https://github.com/liujunnbb-star/ReproCheck) | 科研仓库开源前静态审计：密钥泄漏、未锁依赖、缺种子、硬编码路径、Notebook 输出与许可 | 21 |
| `$env-audit` | [EnvAudit](https://github.com/liujunnbb-star/EnvAudit) | 静态审计 Python/ML 环境依赖：未声明 AST 导入、跨清单版本冲突、本机 wheel 与平台专属包 | 13 |

### 4. 文献综述、基金本子与专利（`--category literature-grants`）

| Skill | 仓库 | 解决的核心问题 | 测试数 |
|---|---|---|---:|
| `$lit-matrix` | [LitMatrix](https://github.com/liujunnbb-star/LitMatrix) | Markdown 论文笔记 → 方法/数据/指标/局限对比矩阵（MD/CSV/LaTeX）与缺失元数据审计 | 13 |
| `$grant-check` | [GrantCheck](https://github.com/liujunnbb-star/GrantCheck) | 基金/开题本子体检：必填章节、预算加总与类别上限、正文与预算表一致性、成员月数与目标追溯 | 12 |
| `$claim-craft` | [ClaimCraft](https://github.com/liujunnbb-star/ClaimCraft) | 中文专利权利要求书形式检查：编号、依赖图、多项从属规则、所述先行基础、模糊词与附图标记 | 18 |

### 5. 表达润色、汇报 PPT 与会议（`--category writing-slides`）

| Skill | 仓库 | 解决的核心问题 | 测试数 |
|---|---|---|---:|
| `$plain-talk` | [PlainTalk](https://github.com/liujunnbb-star/PlainTalk) | 检测中英文 AI 套话、长句、模糊强调词与模板结构，给出平实改写建议 | 14 |
| `$deck-forge` | [DeckForge](https://github.com/liujunnbb-star/DeckForge) | 扫描项目文档/CSV/图片生成大纲与密度检查，纯标准库 OOXML 输出真实 16:9 `.pptx` 与讲稿 | 15 |
| `$meeting-miner` | [MeetingMiner](https://github.com/liujunnbb-star/MeetingMiner) | 从 Markdown 会议/组会记录提取决定、行动项、负责人、截止日期与未决问题 | 11 |

### 6. 效率工具与 Skill 质检（`--category workflow-ops`）

| Skill | 仓库 | 解决的核心问题 | 测试数 |
|---|---|---|---:|
| `$version-sweep` | [VersionSweep](https://github.com/liujunnbb-star/VersionSweep) | 识别旧版本与 SHA-256 精确重复文件、推荐保留项、支持 dry-run 与带清单归档 | 12 |
| `$win-adapt` | [WinAdapt](https://github.com/liujunnbb-star/WinAdapt) | 将 Unix Shell 命令/脚本转为 Windows PowerShell 并审计不兼容与高风险写法 | 13 |
| `$progress-pulse` | [ProgressPulse](https://github.com/liujunnbb-star/ProgressPulse) | 本地 JSON 跟踪任务进度、耗时、停滞告警与额度消耗，输出 Markdown/JSON 报告 | 16 |
| `$skill-lint` | [SkillLint](https://github.com/liujunnbb-star/SkillLint) | Agent Skill 单仓体检、`sweep` 批量巡检与可复用 GitHub Action（frontmatter、标准库、单测、CI、密钥） | 18 |
| `$release-check` | [ReleaseCheck](https://github.com/liujunnbb-star/ReleaseCheck) | 开源发版前体检：多处版本号与 CHANGELOG 一致性、LICENSE/CI/忽略清单、误留 `.env` 与超大二进制 | 12 |
| `$doc-sync` | [DocSync](https://github.com/liujunnbb-star/DocSync) | 中英文双语文档一致性审计：本地死链、语义版本号漂移、互跳语言链接、标题与代码块对齐 | 12 |
| `$config-diff` | [ConfigDiff](https://github.com/liujunnbb-star/ConfigDiff) | 实验与部署配置严格对比（JSON/YAML/`.env`/`.ini`）：类型漂移、锁定键保护与敏感值自动脱敏 | 12 |
| `$docker-audit` | [DockerAudit](https://github.com/liujunnbb-star/DockerAudit) | Dockerfile 与 Compose 静态安全体检：未锁镜像、root 运行、`curl\|sh`、特权模式、`docker.sock` 与密钥 | 12 |
| `$sql-guard` | [SQLGuard](https://github.com/liujunnbb-star/SQLGuard) | SQL 迁移离线护栏：拦截 `DROP`/`TRUNCATE`、无 `WHERE` 删改、`NOT NULL` 缺默认值与非并发建索引 | 12 |

---

## 统一工程规范

1. **离线确定性内核**：纯 Python 标准库、零第三方运行时依赖、不联网、不执行被审计仓库代码。
2. **统一退出码约定**：`0` 通过（允许 INFO）、`1` 存在告警或回归、`2` 存在 ERROR 或输入无效。
3. **绝不编造与静默改动**：脚本只基于确定性证据输出文件与行号，任何原文/数据改动均需用户确认。
4. **隐私安全优先**：所有公开示例均采用合成虚构数据，不含真实论文、实验数据或密钥；私有报告默认留本地。
5. **自动化验证**：全部 35 个独立 Skill 仓库均通过 `SkillLint v0.2.0` **100/100** 体检，所有带 CI 仓库在 GitHub Actions 均全绿。

## 许可证

MIT，详见 [LICENSE](LICENSE) 与 [CONTRIBUTING.md](CONTRIBUTING.md)。
