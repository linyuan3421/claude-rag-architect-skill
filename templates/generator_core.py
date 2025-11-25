# [TEMPLATE] 核心生成模块
# 架构师请注意：必须使用 yield 实现流式输出。

class GenerationModule:
    def __init__(self, llm, config):
        self.llm = llm
        self.config = config

    def route_query(self, query: str) -> str:
        """
        意图路由
        Prompt 来源: 请使用 templates/prompts/meta-prompts.md 生成
        """
        # [代码实现...]
        pass

    def rewrite_query(self, query: str) -> str:
        """
        查询重写
        Prompt 来源: 请使用 templates/prompts/meta-prompts.md 生成
        """
        # [代码实现...]
        pass

    def generate_stream(self, query: str, context: List, intent: str):
        """
        流式生成回答
        """
        # 1. 选择 Prompt 模板 (基于 intent)
        prompt_template = self._get_template(intent)
        
        # 2. 构建 Chain
        chain = prompt_template | self.llm | StrOutputParser()
        
        # 3. 执行流式输出 (Robust Streaming)
        try:
            for chunk in chain.stream({"context": context, "query": query}):
                yield chunk
        except Exception as e:
            yield f"[System Error]: 生成过程中断 - {str(e)}"