# LNY 需求分析（lny-prd）

面向产品经理与需求提出者的轻量需求分析技能：**把需求聊清楚，只记录与本次决定要做的事有关的内容**。不写 PRD 或 spec，不维护四件套、版本目录、评审门禁和估点；spec 属于 coding 的产出。

## 4.0.0 改了什么

- 从「全量 PRD 工作流」（12 个模块、68 份文档）重写为轻量需求分析技能：
  - 迭代（背景、目标）→ 需求单元（`requirement.md`：内容描述、验收标准、明确不做）+ 同级 `attachments/`；
  - `requirement.md` 不写标题；内容描述逐条用动词开头（调查、优化、新增、修改、删除等只是参考，不限类型），每条带 `讨论：` 和可选 `可能涉及：`；
  - 只记支撑本次决定的内容：不写本次不做的、聊过没定的、被否方案，不穷举涉及面；
  - 不写 UI、接口、数据流，不拆任务、不估点、不评审、不做版本快照；
  - 原型只作为本次需求的附件资料，给甲方或评审演示时做到演示质量；
  - 保留旧 PRD 项目迁移规则与原型 `kit/` 资产；移除旧 12 个模块、检查/估点/评审/迭代脚本与宿主探测脚本。

## 目录

~~~text
lny-prd/
├── SKILL.md                       # 唯一入口：分析规则、记录边界、目录约定、交接
├── agents/openai.yaml
├── references/
│   ├── analysis-guide.md          # 怎么问、怎么挑战、四角、假设/未决、缺上文
│   ├── record-format.md           # 迭代/需求单元目录与 Markdown 示例
│   ├── prototype.md               # 原型作为附件资料、演示质量、kit 用法
│   └── legacy-migration.md        # 旧 PRD 项目迁移
├── kit/                           # 原型样式与组件资产（可选）
└── scripts/install-skill.ps1
~~~

## 安装

在 Windows 上从仓库根目录执行：

~~~powershell
pwsh -NoProfile -File .\lny-prd\scripts\install-skill.ps1
~~~

默认在 `$env:USERPROFILE\.agents\skills\lny-prd` 创建指向本仓库 `lny-prd` 目录的 junction；修改源目录立即生效。

## 使用

在需求工作区里调用 `$lny-prd`，直接说你要聊的需求、要写的迭代或要变更的点。技能会先问关键问题，再把决定要做的事按 `iterations/<迭代>/<需求单元>/requirement.md` 落盘（已有目录约定时沿用）。改需求时新开需求单元引用旧内容，不改旧记录；原型、截图、文档、表格放同级 `attachments/`。

## 校验

~~~powershell
python .\scripts\validate-skill-package.py
python .\scripts\run-regression.py
~~~

第一条检查 bundle 元数据、入口 frontmatter、Agent 配置、必备文件、本地链接与旧模块是否已清理；第二条运行产品无关回归，检查入口与参考文档中的关键约定仍存在。
