# 旧 PRD 项目迁移

适用于旧版 LNY PRD 工作流留下的项目（根目录有 `main_spec.md`、`ui_manifest.md`、`api_spec.md`、`feature_spec.md`、`ui/`、`api/`、`feature/`、`pages_prd/`、`prototypes/`、`versions/` 等）。只迁移确定还要继续迭代的项目；不再用的可以不动。

## 规则

1. 根目录主文档（`main_spec.md`）留下并改造为「项目说明 + 迭代索引」：
   - 产品一句话：给谁、解决什么；
   - 迭代列表：每个迭代一个指针；
   - 旧 PRD 归档入口。
   - 删掉版本表、变更记录、四件套索引等旧职责；它只做指路，不再当规格正本。
2. 其余旧文件原样搬进一个归档迭代里的一个归档需求单元的附件目录，不改写、不拆分、不修正旧内容；整棵目录原样搬以保住旧文档之间的相对链接，例如放进 `attachments/legacy-prd/`：

~~~text
项目/
├── main_spec.md                # 改造为项目说明 + 迭代索引
└── iterations/
    ├── 历史基线/
    │   ├── iteration.md        # 背景/目标：旧 PRD 归档
    │   └── 历史PRD归档/
    │       ├── requirement.md  # 内容描述：历史 PRD 归档，只读参考，不再维护
    │       └── attachments/
    │           └── legacy-prd/ # 原样搬入旧文件
    └── <新迭代>/
        ├── iteration.md
        └── <需求单元>/
            ├── requirement.md
            └── attachments/
~~~

3. 归档需求单元的 `内容描述` 只写「历史 PRD 归档，只读参考，不再维护」；验收标准、明确不做留空即可，不要把它伪装成待办需求。
4. 迁移时不要重新整理分类旧资料；以后哪个新需求用到旧资料，就在那个条目的 `讨论：` 里写路径或引用那一段。
5. 从新迭代开始按新规则记录需求；不再生成新的 `main_spec`、`ui/api/feature`、`pages_prd` 或 `versions`，也不让旧 `versions/` 与新迭代互相同步。
