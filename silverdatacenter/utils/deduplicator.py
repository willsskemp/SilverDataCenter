"""
SilverDataCenter - 内容去重工具
使用指纹算法进行内容去重
"""

import hashlib
from difflib import SequenceMatcher
from typing import List, Optional, Tuple


class ContentDeduplicator:
    """内容去重器"""

    def __init__(self, similarity_threshold: float = 0.9):
        """
        初始化去重器

        Args:
            similarity_threshold: 相似度阈值，超过此值视为重复
        """
        self.similarity_threshold = similarity_threshold
        self.fingerprint_cache: dict = {}

    def generate_fingerprint(self, content: str) -> str:
        """
        生成内容指纹

        Args:
            content: 原始内容

        Returns:
            内容指纹（MD5）
        """
        # 标准化：去除空格、换行，统一大小写
        normalized = " ".join(content.split()).lower()

        # 生成 MD5 指纹
        return hashlib.md5(normalized.encode("utf-8")).hexdigest()

    def is_duplicate(
        self,
        content: str,
        existing_fingerprints: Optional[List[str]] = None,
    ) -> bool:
        """
        检查内容是否重复

        Args:
            content: 待检查内容
            existing_fingerprints: 现有内容指纹列表

        Returns:
            是否重复
        """
        if existing_fingerprints is None:
            existing_fingerprints = list(self.fingerprint_cache.values())

        fingerprint = self.generate_fingerprint(content)
        return fingerprint in existing_fingerprints

    def get_similarity(self, text1: str, text2: str) -> float:
        """
        计算两段文本的相似度

        Args:
            text1: 文本1
            text2: 文本2

        Returns:
            相似度（0-1）
        """
        return SequenceMatcher(None, text1, text2).ratio()

    def is_similar(
        self,
        content: str,
        existing_contents: List[str],
        threshold: Optional[float] = None,
    ) -> Tuple[bool, float]:
        """
        检查内容是否与现有内容相似

        Args:
            content: 待检查内容
            existing_contents: 现有内容列表
            threshold: 相似度阈值

        Returns:
            (是否相似, 最高相似度)
        """
        if threshold is None:
            threshold = self.similarity_threshold

        max_similarity = 0.0

        for existing in existing_contents:
            similarity = self.get_similarity(content, existing)
            if similarity > max_similarity:
                max_similarity = similarity
            if similarity >= threshold:
                return True, similarity

        return False, max_similarity

    def add_fingerprint(self, content: str, key: Optional[str] = None) -> str:
        """
        添加内容指纹到缓存

        Args:
            content: 内容
            key: 缓存键，如不指定则使用指纹作为键

        Returns:
            内容指纹
        """
        fingerprint = self.generate_fingerprint(content)
        if key is None:
            key = fingerprint
        self.fingerprint_cache[key] = fingerprint
        return fingerprint

    def clear_cache(self) -> None:
        """清空指纹缓存"""
        self.fingerprint_cache.clear()

    @staticmethod
    def normalize_title(title: str) -> str:
        """
        标准化标题（用于标题去重）

        Args:
            title: 原始标题

        Returns:
            标准化后的标题
        """
        # 去除特殊字符和空格
        normalized = title.strip()
        # 移除常见的标题修饰词
        normalized = normalized.replace("最新", "")
        normalized = normalized.replace("重磅", "")
        normalized = normalized.replace("刚刚", "")
        normalized = normalized.replace("官方发布", "")
        return normalized
