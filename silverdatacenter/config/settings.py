"""
SilverDataCenter - 配置管理
使用 Pydantic Settings 进行配置管理
"""

from functools import lru_cache
from pathlib import Path
from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """应用配置"""

    # ====================
    # 项目基础配置
    # ====================
    PROJECT_NAME: str = "SilverDataCenter"
    PROJECT_VERSION: str = "0.1.0"
    PROJECT_DESCRIPTION: str = "中老年健康理财数据中心"
    DEBUG: bool = False

    # ====================
    # 数据库配置
    # ====================
    DATABASE_URL: str = "postgresql://sdc_user:password@localhost:5432/silverdata"
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "silverdata"
    DB_USER: str = "sdc_user"
    DB_PASSWORD: str = "password"

    # ====================
    # Redis 配置
    # ====================
    REDIS_URL: str = "redis://localhost:6379/0"
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    REDIS_PASSWORD: Optional[str] = None

    # ====================
    # Temporal 配置
    # ====================
    TEMPORAL_HOST: str = "localhost:7233"
    TEMPORAL_NAMESPACE: str = "default"
    TEMPORAL_TASK_QUEUE: str = "silverdata-task-queue"

    # ====================
    # 智谱 AI 配置
    # ====================
    ZHIPUAI_API_KEY: str = ""
    ZHIPUAI_EMBEDDING_API_KEY: str = ""
    ZHIPUAI_MODEL: str = "glm-4"
    ZHIPUAI_EMBEDDING_MODEL: str = "embedding-2"

    # ====================
    # 应用配置
    # ====================
    LOG_LEVEL: str = "INFO"
    MAX_RETRIES: int = 3
    REQUEST_TIMEOUT: int = 30
    WORKER_CONCURRENCY: int = 10

    # ====================
    # 采集配置
    # ====================
    COLLECT_INTERVAL_HOURS: int = 6
    USER_AGENT: str = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

    # ====================
    # AI 角色设定
    # ====================
    AI_ROLE: str = "你是20年经验、说话慢条斯理、极具耐心且懂技术的社区医生/理财经理"

    # ====================
    # 向量搜索配置
    # ====================
    VECTOR_DIMENSION: int = 1536
    VECTOR_TOP_K: int = 10
    VECTOR_SCORE_THRESHOLD: float = 0.7

    # ====================
    # 图片生成配置
    # ====================
    IMAGE_WIDTH: int = 1080
    IMAGE_HEIGHT: int = 1920
    IMAGE_QUALITY: int = 95
    FONT_PATH: Optional[str] = None

    # ====================
    # 业务边界配置
    # ====================
    FORBIDDEN_KEYWORDS: list = [
        "处方",
        "诊断",
        "用药",
        "治疗",
        "开药",
    ]

    ALLOWED_OFFICIAL_DOMAINS: list = [
        "mohrss.gov.cn",
        "mca.gov.cn",
        "nhsa.gov.cn",
        "gov.cn",
    ]

    # ====================
    # 路径配置
    # ====================
    BASE_DIR: Path = Path(__file__).parent.parent.parent
    CONFIG_DIR: Path = BASE_DIR / "silverdatacenter" / "config"
    LOGS_DIR: Path = BASE_DIR / "logs"
    FONT_DIR: Path = BASE_DIR / "fonts"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    def get_database_url_sync(self) -> str:
        """获取同步数据库连接字符串"""
        return self.DATABASE_URL.replace("+asyncpg", "")

    def get_region_codes_path(self) -> Path:
        """获取行政区划编码文件路径"""
        return self.CONFIG_DIR / "region_codes.json"

    def get_sources_config_path(self) -> Path:
        """获取数据源配置文件路径"""
        return self.CONFIG_DIR / "sources.yaml"


@lru_cache
def get_settings() -> Settings:
    """获取配置单例"""
    return Settings()


# 全局配置实例
settings = get_settings()
