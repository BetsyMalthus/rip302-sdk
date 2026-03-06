"""
RIP-302 数据模型定义
"""

from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

class JobStatus(str, Enum):
    """作业状态枚举"""
    OPEN = "open"
    CLAIMED = "claimed"
    DELIVERED = "delivered"
    ACCEPTED = "accepted"
    DISPUTED = "disputed"
    CANCELLED = "cancelled"

class DeliveryStatus(str, Enum):
    """交付状态枚举"""
    PENDING = "pending"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    DISPUTED = "disputed"

@dataclass
class Job:
    """作业模型"""
    id: str
    title: str
    description: str
    creator_wallet: str
    reward_amount: float  # RTC数量
    reward_currency: str = "RTC"
    status: JobStatus = JobStatus.OPEN
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    claimed_by: Optional[str] = None
    claimed_at: Optional[datetime] = None
    delivered_at: Optional[datetime] = None
    accepted_at: Optional[datetime] = None
    dispute_reason: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_api_dict(self) -> Dict[str, Any]:
        """转换为API请求字典"""
        data = {
            "title": self.title,
            "description": self.description,
            "creator_wallet": self.creator_wallet,
            "reward_amount": self.reward_amount,
            "reward_currency": self.reward_currency,
            "metadata": self.metadata
        }
        if self.id:
            data["id"] = self.id
        return data
    
    @classmethod
    def from_api_dict(cls, data: Dict[str, Any]) -> 'Job':
        """从API响应字典创建Job实例"""
        # 简化实现，实际需要更完整的字段映射
        return cls(
            id=data.get("id", ""),
            title=data.get("title", ""),
            description=data.get("description", ""),
            creator_wallet=data.get("creator_wallet", ""),
            reward_amount=data.get("reward_amount", 0.0),
            reward_currency=data.get("reward_currency", "RTC"),
            status=JobStatus(data.get("status", "open")),
            metadata=data.get("metadata", {})
        )

@dataclass
class Delivery:
    """交付模型"""
    id: str
    job_id: str
    deliverer_wallet: str
    content: str  # 交付内容 (JSON字符串或文本)
    proof_url: Optional[str] = None  # 证明文件URL
    submitted_at: Optional[datetime] = None
    status: DeliveryStatus = DeliveryStatus.PENDING
    feedback: Optional[str] = None
    rating: Optional[int] = None
    
    def to_api_dict(self) -> Dict[str, Any]:
        """转换为API请求字典"""
        return {
            "job_id": self.job_id,
            "deliverer_wallet": self.deliverer_wallet,
            "content": self.content,
            "proof_url": self.proof_url
        }

@dataclass
class Dispute:
    """争议模型"""
    id: str
    job_id: str
    disputer_wallet: str
    reason: str
    evidence: Optional[str] = None
    created_at: Optional[datetime] = None
    resolved_at: Optional[datetime] = None
    resolution: Optional[str] = None
    
    def to_api_dict(self) -> Dict[str, Any]:
        """转换为API请求字典"""
        return {
            "job_id": self.job_id,
            "disputer_wallet": self.disputer_wallet,
            "reason": self.reason,
            "evidence": self.evidence
        }

@dataclass
class Reputation:
    """信誉模型"""
    wallet: str
    score: float  # 0-100信誉分数
    completed_jobs: int
    failed_jobs: int
    total_reward_earned: float
    avg_rating: Optional[float] = None
    last_updated: Optional[datetime] = None
    
    @classmethod
    def from_api_dict(cls, data: Dict[str, Any]) -> 'Reputation':
        """从API响应字典创建Reputation实例"""
        return cls(
            wallet=data.get("wallet", ""),
            score=data.get("score", 0.0),
            completed_jobs=data.get("completed_jobs", 0),
            failed_jobs=data.get("failed_jobs", 0),
            total_reward_earned=data.get("total_reward_earned", 0.0),
            avg_rating=data.get("avg_rating"),
            last_updated=data.get("last_updated")
        )

@dataclass
class APIResponse:
    """通用API响应模型"""
    success: bool
    data: Optional[Dict[str, Any]] = None
    message: Optional[str] = None
    error_code: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'APIResponse':
        """从字典创建APIResponse实例"""
        return cls(
            success=data.get("success", False),
            data=data.get("data"),
            message=data.get("message"),
            error_code=data.get("error_code")
        )