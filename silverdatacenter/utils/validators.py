"""
SilverDataCenter - 数据验证工具
"""

import re
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

from silverdatacenter.config.settings import settings


class DataValidator:
    """数据验证器"""

    @staticmethod
    def validate_url(url: str) -> bool:
        """
        验证 URL 格式

        Args:
            url: 待验证的 URL

        Returns:
            是否有效
        """
        url_pattern = re.compile(
            r"^https?://"  # http:// or https://
            r"(?:\S+(?::\S*)?@)?"  # username:password authentication
            r"(?:[a-z0-9\u00a1-\uffff](?:[a-z0-9\u00a1-\uffff-]{0,62}"
            r"[a-z0-9\u00a1-\uffff])?\.)+"  # domain...
            r"(?:[a-z\u00a1-\uffff]{2,})\."  # TLD
            r"(?:[0-9]{1,3}\.){3}[0-9]{1,3})"  # OR ip
            r"(?::\d{2,5})?"  # port
            r"(?:[/?#]\S*)?$",  # resource path
            re.UNICODE,
        )
        return url_pattern.match(url) is not None

    @staticmethod
    def validate_date(date_str: str, date_format: str = "%Y-%m-%d") -> Optional[datetime]:
        """
        验证日期格式

        Args:
            date_str: 日期字符串
            date_format: 日期格式

        Returns:
            解析后的 datetime 对象，无效返回 None
        """
        try:
            return datetime.strptime(date_str, date_format)
        except ValueError:
            return None

    @staticmethod
    def validate_region_code(code: str, region_data: Dict[str, Any]) -> bool:
        """
        验证行政区划代码

        Args:
            code: 行政区划代码
            region_data: 行政区划数据

        Returns:
            是否有效
        """
        # 6位数字
        if not re.match(r"^\d{6}$", code):
            return False

        # 检查是否在数据中
        regions = region_data.get("regions", {})
        for region in regions.values():
            if region.get("code") == code:
                return True
            for city_code in region.get("cities", {}).values():
                if city_code == code:
                    return True

        return False

    @staticmethod
    def validate_phone(phone: str) -> bool:
        """
        验证手机号

        Args:
            phone: 手机号

        Returns:
            是否有效
        """
        return bool(re.match(r"^1[3-9]\d{9}$", phone))

    @staticmethod
    def validate_email(email: str) -> bool:
        """
        验证邮箱

        Args:
            email: 邮箱地址

        Returns:
            是否有效
        """
        return bool(re.match(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", email))

    @staticmethod
    def sanitize_html(html: str) -> str:
        """
        简单的 HTML 清理（移除标签，保留文本）

        Args:
            html: HTML 内容

        Returns:
            纯文本内容
        """
        # 移除 HTML 标签
        clean_text = re.sub(r"<[^>]+>", "", html)
        # 移除多余空格
        clean_text = " ".join(clean_text.split())
        return clean_text

    @staticmethod
    def extract_urls(text: str) -> List[str]:
        """
        从文本中提取 URL

        Args:
            text: 文本内容

        Returns:
            URL 列表
        """
        url_pattern = re.compile(
            r"https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+[/\w .-]*/?"
        )
        return url_pattern.findall(text)

    @staticmethod
    def validate_business_boundary(
        content: str,
        source_url: str = "",
        forbidden_keywords: Optional[List[str]] = None,
        allowed_official_domains: Optional[List[str]] = None,
    ) -> Tuple[bool, Optional[str]]:
        """
        验证内容是否符合业务边界

        Args:
            content: 待验证内容
            source_url: 来源 URL
            forbidden_keywords: 禁用关键词列表
            allowed_official_domains: 允许的官方域名

        Returns:
            (是否通过, 拒绝原因)
        """
        if forbidden_keywords is None:
            forbidden_keywords = settings.FORBIDDEN_KEYWORDS
        if allowed_official_domains is None:
            allowed_official_domains = settings.ALLOWED_OFFICIAL_DOMAINS

        # 检查是否为官方来源
        is_official = any(domain in source_url for domain in allowed_official_domains)

        # 检查禁用关键词
        for keyword in forbidden_keywords:
            if keyword in content and not is_official:
                return False, f"包含禁止关键词: {keyword}"

        return True, None

    @staticmethod
    def validate_content_length(
        content: str, min_length: int = 100, max_length: int = 10000
    ) -> Tuple[bool, Optional[str]]:
        """
        验证内容长度

        Args:
            content: 内容
            min_length: 最小长度
            max_length: 最大长度

        Returns:
            (是否通过, 拒绝原因)
        """
        if len(content) < min_length:
            return False, f"内容过短，至少需要 {min_length} 字符"

        if len(content) > max_length:
            return False, f"内容过长，最多支持 {max_length} 字符"

        return True, None

    @staticmethod
    def validate_content_quality(content: str) -> Dict[str, Any]:
        """
        验证内容质量

        Args:
            content: 内容

        Returns:
            质量评分结果
        """
        scores = {
            "length_score": 0.0,
            "structure_score": 0.0,
            "readability_score": 0.0,
            "total_score": 0.0,
        }

        # 长度评分
        length = len(content)
        if length >= 500:
            scores["length_score"] = 1.0
        elif length >= 300:
            scores["length_score"] = 0.7
        elif length >= 100:
            scores["length_score"] = 0.5
        else:
            scores["length_score"] = 0.2

        # 结构评分（是否有段落分隔）
        paragraphs = content.split("\n\n")
        if len(paragraphs) >= 3:
            scores["structure_score"] = 1.0
        elif len(paragraphs) >= 2:
            scores["structure_score"] = 0.6
        else:
            scores["structure_score"] = 0.3

        # 可读性评分（简单判断：中文比例、标点符号使用）
        chinese_chars = len(re.findall(r"[\u4e00-\u9fff]", content))
        if length > 0:
            chinese_ratio = chinese_chars / length
        else:
            chinese_ratio = 0

        if chinese_ratio > 0.7:
            scores["readability_score"] = 1.0
        elif chinese_ratio > 0.5:
            scores["readability_score"] = 0.8
        else:
            scores["readability_score"] = 0.5

        # 综合评分
        weights = {
            "length_score": 0.3,
            "structure_score": 0.3,
            "readability_score": 0.4,
        }
        scores["total_score"] = sum(
            scores[key] * weights[key] for key in weights
        )

        return scores
