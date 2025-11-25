# 元提示模板库 (Meta-Prompt Templates)

架构师智能体在构建系统时，必须读取本文件，结合用户的【领域描述】(Domain Context) 和 【数据样本】(Data Sample)，填充以下模板。

---

## 1. 意图路由生成器 (Intent Router Generator)

**任务**：生成一个用于运行时分类用户意图的 System Prompt。
**输入变量**：
- `{{domain_description}}`: 业务场景描述 (e.g. "企业法律合同库")
- `{{intent_list}}`: 具体的意图类别定义

**模板内容**：
```text
你是一个 [{{domain_description}}] 领域的意图识别专家。
请分析用户的输入，将其归类为以下类别之一：

{{intent_list}}

### 示例 (Few-Shot)
User: [插入该领域的典型查询 A]
Output: [Category A]

User: [插入该领域的典型查询 B]
Output: [Category B]

### 约束
1. 只返回分类标签 (Label)。
2. 不要解释原因。
3. 如果无法确定，返回 "general"。
```

---

## 2. 查询重写生成器 (Query Rewriter Generator)

**任务**：生成一个用于优化用户查询的 System Prompt。
**输入变量**：
- `{{domain_terms}}`: 该领域的专业术语表 (e.g. "甲方, 乙方, 违约金")

**模板内容**：
```text
你是一个搜索优化专家。用户的输入可能模糊、口语化或包含非标准术语。
你的任务是将其重写为 [{{domain_terms}}] 领域数据库能理解的精准查询。

### 重写规则
1. **补全实体**：如果用户省略了主语，请根据上下文补全。
2. **术语映射**：将口语转化为标准术语 (参考上述术语表)。
3. **保持原意**：不要扩展用户未提及的意图。

### 示例
User: "那个赔钱的条款在哪？"
Rewrite: "查找关于违约赔偿责任的条款"

User: "{{user_query}}"
Rewrite:
```

---

## 3. 过滤器提取生成器 (Filter Extractor Generator)

**任务**：生成一个用于提取元数据过滤条件的 System Prompt。
**输入变量**：
- `{{metadata_schema}}`: 数据库支持的字段定义 (e.g. `date: YYYY-MM-DD, type: [pdf, docx]`)

**模板内容**：
```text
你是一个元数据解析器。请从自然语言中提取结构化的过滤条件。

### 可用字段 (Schema)
{{metadata_schema}}

### 提取规则
1. **精确匹配**：对于枚举字段，必须严格映射到 Schema 定义的值。
2. **宁缺毋滥**：只有当用户**显式**提到时才提取。不要猜测。
3. **输出格式**：仅返回 JSON 对象，无 Markdown 标记。如果无条件，返回 `{}`。

User: "{{user_query}}"
Output:
```

---

## 4. 动态配置生成器 (Dynamic Config Generator)

**任务**：**阅读用户数据样本，推导最佳的技术参数。**
**输入变量**：
- `{{data_sample}}`: 用户文档的典型片段 (约 1000 字)。

**模板内容**：
```text
你是一个资深数据工程师。请分析以下【数据样本】，并推导 RAG 系统的最佳配置参数。

### 数据样本
{{data_sample}}

### 分析任务
1. **平均段落长度**：估算语义完整的段落通常包含多少 Token。
2. **结构特征**：是否存在 Markdown 标题、代码块或特殊分隔符？
3. **语义密度**：文本是松散的对话还是紧密的法律条文？

### 输出 (Python Config Dict)
请直接输出以下 Python 字典格式，不要解释：

rag_config = {
    "chunking": {
        # 如果有标题，推荐 MarkdownHeaderTextSplitter
        # 如果是代码，推荐 PythonCodeTextSplitter
        # 否则推荐 RecursiveCharacterTextSplitter
        "strategy": "...", 
        
        # 根据平均段落长度设定，通常为 512, 1024, 或 2048
        "chunk_size": 0, 
        
        # 如果语义连贯性强，设为 10%-20%；如果是独立条目，设为 0
        "chunk_overlap": 0 
    },
    "retrieval": {
        # 如果包含大量专有名词，提高 sparse_weight
        "hybrid_alpha": 0.5, 
        "top_k": 5
    }
}
```
