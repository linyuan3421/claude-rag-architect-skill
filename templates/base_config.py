# [TEMPLATE] 基础配置模块
# 架构师请注意：在生成代码时，请根据 Phase 2 的设计蓝图修改默认值。

import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()

@dataclass
class Config:
    """
    全局配置类，管理所有系统参数。
    """
    
    # --- 1. 基础路径配置 ---
    BASE_DIR: Path = Path(__file__).parent.parent
    DATA_DIR: Path = BASE_DIR / "data"
    INDEX_DIR: Path = BASE_DIR / "vector_index"
    LOG_DIR: Path = BASE_DIR / "logs"

    # --- 2. 模型配置 (LLM & Embedding) ---
    LLM_MODEL_NAME: str = os.getenv("LLM_MODEL_NAME", "qwen-plus-latest")
    EMBEDDING_MODEL_NAME: str = os.getenv("EMBEDDING_MODEL_NAME", "text-embedding-3-small")
    
    # API Keys (必须从环境变量获取)
    DASHSCOPE_API_KEY: str = os.getenv("DASHSCOPE_API_KEY") # 如果使用通义千问

    # --- 3. 分块策略配置 (Chunking) ---
    # [动态填充]: 这些值应由 Dynamic Config Generator 推导得出
    CHUNK_SIZE: int = 512  
    CHUNK_OVERLAP: int = 50
    
    # --- 4. 检索策略配置 (Retrieval) ---
    # 混合检索权重 (0.0 - 1.0)
    HYBRID_ALPHA: float = 0.5 
    
    # 召回数量 (Recall)
    RECALL_TOP_K: int = 30 
    
    # 重排序模型 (Rerank)
    ENABLE_RERANK: bool = True
    RERANK_MODEL_NAME: str = "BAAI/bge-reranker-base"
    FINAL_TOP_K: int = 5  # 送入 LLM 的最终文档数
    
    # 阈值过滤 (Score Threshold)
    SCORE_THRESHOLD: float = 0.35

    def validate(self):
        """启动前自检"""
        if not self.OPENAI_API_KEY:
            raise ValueError("环境变量 OPENAI_API_KEY 未设置")
        
        # 自动创建目录
        self.DATA_DIR.mkdir(parents=True, exist_ok=True)
        self.INDEX_DIR.mkdir(parents=True, exist_ok=True)
        self.LOG_DIR.mkdir(parents=True, exist_ok=True)

# 实例化配置对象
config = Config()
config.validate()