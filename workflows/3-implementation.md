# 步骤 3: 代码实现 (Implementation)

将架构蓝图转化为代码。

## 核心指令
1.  **读取骨架**: 
    - 读取 `templates/code/retriever_core.py`。
    - 读取 `templates/code/generator_core.py`。
    - **不要从零开始写**，必须基于这些骨架进行填充和适配。

2.  **生成 Prompt**:
    - 读取 `templates/prompts/meta-prompts.md`。
    - 结合用户的业务领域（如“法律”、“医疗”），生成具体的 Runtime Prompts 填入代码中。

3.  **组装 Main**:
    - 参考 `base_config.py` 生成配置文件。
    - 编写 `main.py` 将检索和生成模块串联。

## 质量要求
- 必须保留骨架中的 `try-except` 和 `logging`。
- 必须保留骨架中的 `yield` 流式逻辑。