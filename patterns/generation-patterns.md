# 生成设计模式 (Generation Patterns)

本知识库定义了 LLM 生成阶段的架构模式。架构师应根据任务复杂度选择合适的生成策略。

## 1. 直接生成 (Direct Retrieval-Augmented Generation)
- **模式**：`Retrieve -> Concat Context -> Generate`。
- **适用场景**：
    - 简单事实性问答。
    - 单轮对话。
    - 低延迟要求场景。
- **Prompt 策略**：
    - 必须包含 `Role` (角色设定)。
    - 必须包含 `Constraints` (约束条件，如“仅基于上下文回答”)。

## 2. 思维链 (Chain of Thought, CoT)
- **模式**：引导模型在给出最终答案前，先输出推理步骤。
- **适用场景**：
    - 数学计算。
    - 逻辑推理。
    - 复杂归因分析。
- **Prompt 策略**：
    - 添加指令：“Let's think step by step” 或 “请先列出分析步骤，再给出结论”。

## 3. ReAct (Reason + Act) / Tool Use
- **模式**：`Thought -> Action (Call Tool) -> Observation -> Thought -> Final Answer`。
- **适用场景**：
    - 需要实时数据（搜索、API）。
    - 需要精确计算（Calculator）。
    - 需要多步交互（Text-to-SQL 纠错）。
- **实现要点**：
    - 必须定义清晰的 Tool Definition (Function Calling Schema)。
    - 必须处理 Tool Execution Error（工具执行错误）。

## 4. 结构化输出 (Structured Output)
- **模式**：强制模型输出 JSON、XML 或 Pydantic 对象。
- **适用场景**：
    - 下游程序需要解析数据（如意图分类、实体提取）。
    - 前端需要渲染特定组件（如图表、表格）。
- **实现要点**：
    - 使用 `JSON Mode` (如果模型支持)。
    - Prompt 中必须提供 Few-Shot 示例，明确字段定义。
    - 代码层必须包含 JSON 解析与校验逻辑 (Try-Catch-Retry)。

## 5. 流式传输 (Streaming)
- **机制**：Token-by-Token 实时输出。
- **适用场景**：
    - 所有面向用户的 Chat 界面。
- **价值**：显著降低用户感知的 TTFT (Time to First Token)。
- **代码要求**：
    - 生成函数必须设计为 Generator (使用 `yield`)。
    - 必须处理流式过程中的异常中断。

## 6. 引用与溯源 (Citations)
- **机制**：在生成内容中标注来源文档。
- **实现要点**：
    - Prompt 要求：“在回答中引用原文片段或 ID”。
    - 代码层：将检索到的 `Source Metadata` 附在最终响应中返回。