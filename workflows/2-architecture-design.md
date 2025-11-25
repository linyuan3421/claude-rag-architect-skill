# 步骤 2: 架构设计决策矩阵 (Architecture Design Matrix)

基于 Domain Profile，查阅以下矩阵确定技术方案。
**核心原则：所有参数必须根据数据特征动态计算，严禁使用硬编码的默认值。**

## 1. 分块策略与参数推导 (Chunking Strategy)

| 数据特征 | 推荐策略 | 参数推导逻辑 (Heuristics) |
| :--- | :--- | :--- |
| **Markdown / 研报** | **结构化分块** | **Chunk Size**: 由 Header 结构自然决定，不强制限制。<br>**Overlap**: 0 (结构化通常无需重叠)。 |
| **代码 (Python/Java)** | **代码专用分块** | **Chunk Size**: 覆盖平均函数/类长度 (通常 800-1500 tokens)。<br>**Overlap**: 0 (避免切断代码逻辑)。 |
| **高密度长文档** | **父子索引** | **Parent Size**: 2000-4000 tokens (取决于 LLM 上下文窗口)。<br>**Child Size**: 200-500 tokens (取决于 Embedding 模型最佳区间)。<br>**Ratio**: 建议 Parent/Child 比例约为 5:1 到 8:1。 |
| **无结构文本** | **递归字符分块** | **Chunk Size**: <br>- `Small` (256-512): 适合精细问答。<br>- `Large` (1024+): 适合摘要/宏观分析。<br>**Overlap**: 通常设为 Chunk Size 的 10%-15%。 |

## 2. 检索策略与 Top-K (Retrieval Strategy)

| 业务需求 | 架构方案 | Top-K 动态设定 |
| :--- | :--- | :--- |
| **通用高精度** | **混合检索 + 重排序** | **Recall K (召回)**: 设为最终生成所需文档数的 5-10 倍 (e.g., 30-50)。<br>**Rerank K (精排)**: 取决于 LLM 上下文窗口 (e.g., 5-10)。 |
| **专有名词密集** | **强关键词检索** | 提高 BM25 的权重 (alpha 参数)，或仅使用 Sparse Search。 |
| **多维筛选** | **元数据前置过滤** | 必须实现 `Metadata Extractor`。 |

## 3. 生成与编排策略 (Orchestration)

| 交互模式 | 推荐架构 |
| :--- | :--- |
| **简单问答** | **Direct RAG** (Retrieve -> Generate)。 |
| **复杂意图** | **Router RAG**: 意图分类 -> 分流处理。 |
| **模糊查询** | **+ Query Rewrite**: 必须引入查询重写。 |

## 产出要求
输出《技术架构蓝图》，必须包含：
1.  **Chunking Config**: 具体的 `chunk_size`, `chunk_overlap` 数值及其**计算依据**。
2.  **Retrieval Config**: `top_k`, `score_threshold` (阈值) 的设定。
3.  **Rationale**: 解释为什么这组参数适合当前数据。