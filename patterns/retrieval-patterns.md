# 检索设计模式 (Retrieval Patterns)

本知识库定义了不同检索策略的适用场景、优劣势及实现要点。架构师应基于 `Domain Profile` 选择最优组合。

## 1. 密集检索 (Dense Retrieval)
- **机制**：基于 Embedding 向量的余弦相似度匹配。
- **适用场景**：
    - 语义模糊查询（如“怎么做那个红色的菜？”）。
    - 跨语言检索。
    - 同义词/近义词匹配。
- **局限性**：
    - 对专有名词、精确数值、代码片段的匹配能力弱（“词汇鸿沟”）。
    - 易受训练数据分布影响，产生领域漂移。

## 2. 稀疏检索 (Sparse Retrieval / Keyword Search)
- **机制**：基于词频统计（TF-IDF / BM25）。
- **适用场景**：
    - 精确匹配需求（如查询错误码 `0x8004`，特定型号 `iPhone 15 Pro`）。
    - 低频词、生僻词检索。
- **局限性**：
    - 无法理解语义关联（“汽车”匹配不到“轿车”）。

## 3. 混合检索 (Hybrid Search) - *推荐默认配置*
- **机制**：并行执行 Dense + Sparse 检索，通过 RRF (Reciprocal Rank Fusion) 算法融合结果。
- **优势**：互补性强，显著提升 Recall（召回率）。
- **实现标准**：
    - 向量检索 Top-K: 30
    - 关键词检索 Top-K: 30
    - RRF 平滑参数 k: 60

## 4. 重排序 (Re-ranking) - *生产级必选*
- **机制**：使用 Cross-Encoder 模型对召回的候选集（Candidate Set）进行逐对精细打分。
- **适用场景**：
    - 语料库规模较大 (>10k chunks)。
    - 对 Precision（精确率）要求极高的场景。
- **策略**：
    - 粗排（Recall）: 召回 Top-50。
    - 精排（Precision）: 截取 Top-5 送入 LLM。
- **代价**：增加推理延迟（Latency），需权衡 CPU/GPU 资源。

## 5. 结构化/图检索 (Structured / Graph Retrieval)
- **机制**：利用元数据过滤或图谱遍历。
- **Pre-filtering (前置过滤)**：
    - 场景：电商筛选（价格区间）、文档版本控制。
    - 实现：需配合意图识别模块提取 Filter Condition。
- **GraphRAG (图增强)**：
    - 场景：多跳推理（A->B->C）、全库宏观摘要、实体关系追踪（资金流向）。
    - 实现：需构建 Neo4j/NetworkX，利用 Cypher 查询邻居节点。

## 6. 上下文增强 (Contextual Retrieval)
- **机制**：Parent-Child Indexing（父子索引）或 Sentence Window（句子窗口）。
- **原则**：
    - **检索小块**：提高匹配精准度。
    - **生成大块**：提供完整上下文，减少断章取义。