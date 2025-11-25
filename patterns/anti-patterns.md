# 反模式与风险规避 (Anti-Patterns & Mitigation)

本清单定义了在 RAG 系统构建中**严禁出现**的设计缺陷。架构师必须在代码生成阶段主动规避这些问题。

## 1. 检索层反模式 (Retrieval Anti-Patterns)

### A. 盲目 Top-K (Blind Top-K)
- **现象**：无论查询长短或相关性如何，固定检索 Top-K (如 5 个) 文档并全部送入 LLM。
- **风险**：引入无关噪声 (Noise)，导致模型推理能力下降 ("Lost in the Middle" 现象)。
- **修正策略**：
    - 实施 **Threshold Filtering (阈值过滤)**：丢弃相似度分数低于某阈值 (e.g., 0.7) 的文档。
    - 实施 **Re-ranking (重排序)**：先召回 Top-30，精排后截取高信度结果。

### B. 零结果未处理 (Unhandled Empty Results)
- **现象**：当检索器返回空列表 `[]` 时，直接将空上下文送入 LLM 或导致代码报错。
- **风险**：LLM 产生严重幻觉 (Hallucination) 或系统崩溃。
- **修正策略**：
    - 代码层必须包含 `if not documents:` 检查。
    - 定义 **Fallback Response** (兜底回复)，如“知识库中未找到相关信息”。

### C. 过度过滤 (Over-Filtering)
- **现象**：元数据过滤器 (Metadata Filter) 条件过于严格 (AND 逻辑过多)，导致召回率为零。
- **风险**：用户明明在问相关问题，系统却因为分类错误而回答不知道。
- **修正策略**：
    - 实施 **Query Relaxation (查询松弛)**：当严格过滤无结果时，自动移除部分过滤条件重试。

## 2. 生成层反模式 (Generation Anti-Patterns)

### A. 上下文溢出 (Context Overflow)
- **现象**：未计算 Token 数量，直接拼接大量文档，导致超过模型上下文窗口限制。
- **风险**：API 调用失败 (400 Bad Request) 或尾部关键信息被截断。
- **修正策略**：
    - 引入 `TokenTextSplitter` 或在构建 Prompt 前计算 Token 数并截断。

### B. 提示词注入风险 (Prompt Injection Vulnerability)
- **现象**：直接将用户输入拼接到 Prompt 中，未做分隔或清洗。
- **风险**：用户通过恶意指令覆盖系统 Prompt (e.g., "Ignore previous instructions")。
- **修正策略**：
    - 使用清晰的分隔符 (Delimiters)，如 `### Context ###`。
    - 将用户输入放在 Prompt 的末尾。

## 3. 工程层反模式 (Engineering Anti-Patterns)

### A. 硬编码凭证 (Hardcoded Credentials)
- **现象**：API Key、数据库密码直接写在 `.py` 文件中。
- **风险**：安全泄露。
- **修正策略**：
    - 强制使用 `os.getenv()` 读取环境变量。
    - 生成 `.env.example` 模板。

### B. 静默失败 (Silent Failures)
- **现象**：`try-except` 块捕获所有异常 (`Exception`) 但只打印 `pass` 或简单 print，不中断也不报警。
- **风险**：系统处于错误状态但难以调试。
- **修正策略**：
    - 使用 `logger.error(..., exc_info=True)` 记录完整堆栈。
    - 对于关键错误 (如 DB 连接失败)，必须 `raise` 异常以中断启动。

### C. 阻塞式主线程 (Blocking Main Thread)
- **现象**：在 Web 服务 (如 Streamlit/FastAPI) 的主线程中执行耗时的同步 IO 操作 (如大模型推理、网络请求)。
- **风险**：服务在高并发下假死。
- **修正策略**：
    - 使用 `async/await` 异步编程模式。
    - 使用线程池 (`ThreadPoolExecutor`) 处理阻塞任务。