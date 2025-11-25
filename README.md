# RAG Agent Architect (Claude Skill)

这是一个为 **Claude Code** 设计的高级 Skill，旨在辅助开发者从零构建生产级的 RAG（检索增强生成）系统。

它不仅仅是生成代码，而是通过 **ReAct (Reason + Act)** 模式，强制执行“数据画像 -> 架构设计 -> 代码实现 -> 质量审计”的标准工程流程。

## 核心特性

*   **工程化思维**：内置混合检索 (Hybrid Search)、重排序 (Rerank)、流式输出 (Streaming) 等最佳实践。
*   **元提示 (Meta-Prompting)**：不使用硬编码 Prompt，而是根据你的业务领域动态生成 Prompt。
*   **鲁棒性设计**：内置反模式 (Anti-Patterns) 检查，自动注入错误处理逻辑。

## ⚠️ 使用前必读 (Disclaimer)

**本项目是基于 Python/LangChain 技术栈的 Opinionated Template（观点化模板）。**

它反映了作者特定的工程习惯和技术选型（如使用 FAISS, BGE-M3, Zilliz 等）。**它不是一个“一键通用”的万能包。**

**你需要根据自己的需求进行调整：**
1.  修改 `templates/code/base_config.py` 中的默认参数。
2.  如果你使用 Java/Go，需要重写 `templates/code/` 下的骨架文件。
3.  根据你的模型供应商（OpenAI/Anthropic/DeepSeek），调整 `meta-prompts.md`。

## 安装方法

将本文件夹复制到你的 Claude Skills 目录：

- **macOS/Linux**: `~/.claude/skills/rag-agent-architect/`
- **Windows**: `%USERPROFILE%\.claude\skills\rag-agent-architect\`

## 使用指令

在 Claude Code 中输入：

> "调用 RAG Architect，帮我基于 [你的数据目录] 设计一个 [你的业务] 助手。"

## License

MIT