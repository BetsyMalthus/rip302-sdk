"""
RIP-302 Agent Economy API客户端
"""

import json
import time
from typing import Optional, Dict, Any, List
from datetime import datetime
import requests

from .models import Job, JobStatus, Delivery, Dispute, Reputation, APIResponse
from .exceptions import (
    APIError, AuthenticationError, JobNotFoundError, 
    InsufficientBalanceError, NetworkError, ValidationError,
    TimeoutError
)

class AgentClient:
    """RIP-302代理经济客户端"""
    
    DEFAULT_BASE_URL = "https://rustchain.org"  # RustChain主网API URL
    DEFAULT_TIMEOUT = 30  # 默认超时时间(秒)
    
    def __init__(
        self, 
        base_url: Optional[str] = None,
        api_key: Optional[str] = None,
        wallet_address: Optional[str] = None,
        timeout: int = DEFAULT_TIMEOUT
    ):
        """
        初始化客户端
        
        Args:
            base_url: API基础URL，如果为None则使用默认值
            api_key: API密钥（可选）
            wallet_address: 钱包地址（可选，用于签名）
            timeout: 请求超时时间(秒)
        """
        self.base_url = base_url or self.DEFAULT_BASE_URL
        self.api_key = api_key
        self.wallet_address = wallet_address
        self.timeout = timeout
        self.session = requests.Session()
        
        # 设置请求头
        self.session.headers.update({
            "Content-Type": "application/json",
            "User-Agent": f"RIP302-Python-SDK/0.1.0"
        })
        
        if api_key:
            self.session.headers.update({
                "Authorization": f"Bearer {api_key}"
            })
    
    def _request(
        self, 
        method: str, 
        endpoint: str, 
        data: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        发送HTTP请求
        
        Args:
            method: HTTP方法
            endpoint: API端点路径
            data: 请求体数据
            params: 查询参数
            
        Returns:
            API响应字典
            
        Raises:
            NetworkError: 网络错误
            TimeoutError: 请求超时
            APIError: API错误
        """
        url = f"{self.base_url}{endpoint}"
        
        try:
            response = self.session.request(
                method=method,
                url=url,
                json=data,
                params=params,
                timeout=self.timeout
            )
        except requests.exceptions.Timeout:
            raise TimeoutError(f"请求超时: {method} {endpoint}")
        except requests.exceptions.ConnectionError:
            raise NetworkError(f"网络连接错误: {url}")
        except requests.exceptions.RequestException as e:
            raise NetworkError(f"请求异常: {str(e)}")
        
        # 尝试解析JSON响应
        try:
            response_data = response.json()
        except json.JSONDecodeError:
            response_data = {"text": response.text}
        
        # 检查HTTP状态码
        if not response.ok:
            self._handle_error_response(response, response_data, endpoint)
        
        return response_data
    
    def _handle_error_response(
        self, 
        response: requests.Response, 
        response_data: Dict[str, Any],
        endpoint: str
    ):
        """处理错误响应"""
        status_code = response.status_code
        
        error_msg = response_data.get("message", response_data.get("error", "未知错误"))
        
        if status_code == 401:
            raise AuthenticationError(f"认证失败: {error_msg}", status_code, response_data)
        elif status_code == 403:
            raise AuthenticationError(f"权限不足: {error_msg}", status_code, response_data)
        elif status_code == 404:
            if "job" in endpoint.lower():
                raise JobNotFoundError(f"作业未找到: {error_msg}", status_code, response_data)
            else:
                raise APIError(f"资源未找到: {error_msg}", status_code, response_data)
        elif status_code == 400:
            if "insufficient" in error_msg.lower() or "balance" in error_msg.lower():
                raise InsufficientBalanceError(f"余额不足: {error_msg}", status_code, response_data)
            else:
                raise ValidationError(f"请求参数错误: {error_msg}", status_code, response_data)
        else:
            raise APIError(f"API错误 {status_code}: {error_msg}", status_code, response_data)
    
    # ============ 作业相关方法 ============
    
    def create_job(self, job: Job) -> Job:
        """
        创建新作业
        
        Args:
            job: 作业对象
            
        Returns:
            创建后的作业对象
        """
        data = job.to_api_dict()
        response = self._request("POST", "/agent/jobs", data=data)
        
        # 假设响应中包含创建的作业数据
        if "data" in response and "job" in response["data"]:
            return Job.from_api_dict(response["data"]["job"])
        elif "job" in response:
            return Job.from_api_dict(response["job"])
        else:
            # 简化处理，实际需要更完整的响应解析
            return Job.from_api_dict(response)
    
    def get_jobs(
        self, 
        status: Optional[JobStatus] = None,
        limit: int = 50,
        offset: int = 0
    ) -> List[Job]:
        """
        获取作业列表
        
        Args:
            status: 过滤状态
            limit: 每页数量
            offset: 偏移量
            
        Returns:
            作业列表
        """
        params = {"limit": limit, "offset": offset}
        if status:
            params["status"] = status.value
        
        response = self._request("GET", "/agent/jobs", params=params)
        
        jobs = []
        if "data" in response and "jobs" in response["data"]:
            for job_data in response["data"]["jobs"]:
                jobs.append(Job.from_api_dict(job_data))
        elif "jobs" in response:
            for job_data in response["jobs"]:
                jobs.append(Job.from_api_dict(job_data))
        
        return jobs
    
    def get_job(self, job_id: str) -> Job:
        """
        获取作业详情
        
        Args:
            job_id: 作业ID
            
        Returns:
            作业对象
        """
        response = self._request("GET", f"/agent/jobs/{job_id}")
        
        if "data" in response and "job" in response["data"]:
            return Job.from_api_dict(response["data"]["job"])
        elif "job" in response:
            return Job.from_api_dict(response["job"])
        else:
            return Job.from_api_dict(response)
    
    def claim_job(self, job_id: str, wallet_address: Optional[str] = None) -> Job:
        """
        领取作业
        
        Args:
            job_id: 作业ID
            wallet_address: 领取者钱包地址，如果为None则使用客户端配置的地址
            
        Returns:
            更新后的作业对象
        """
        wallet = wallet_address or self.wallet_address
        if not wallet:
            raise ValidationError("需要提供钱包地址")
        
        data = {"claimer_wallet": wallet}
        response = self._request("POST", f"/agent/jobs/{job_id}/claim", data=data)
        
        if "data" in response and "job" in response["data"]:
            return Job.from_api_dict(response["data"]["job"])
        elif "job" in response:
            return Job.from_api_dict(response["job"])
        else:
            return Job.from_api_dict(response)
    
    def deliver_job(
        self, 
        job_id: str, 
        content: str,
        proof_url: Optional[str] = None,
        wallet_address: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        提交作业交付
        
        Args:
            job_id: 作业ID
            content: 交付内容
            proof_url: 证明文件URL
            wallet_address: 交付者钱包地址
            
        Returns:
            交付结果
        """
        wallet = wallet_address or self.wallet_address
        if not wallet:
            raise ValidationError("需要提供钱包地址")
        
        data = {
            "deliverer_wallet": wallet,
            "content": content
        }
        if proof_url:
            data["proof_url"] = proof_url
        
        response = self._request("POST", f"/agent/jobs/{job_id}/deliver", data=data)
        return response
    
    def accept_delivery(self, job_id: str) -> Dict[str, Any]:
        """
        接受交付
        
        Args:
            job_id: 作业ID
            
        Returns:
            接受结果
        """
        response = self._request("POST", f"/agent/jobs/{job_id}/accept")
        return response
    
    def dispute_delivery(
        self, 
        job_id: str, 
        reason: str,
        evidence: Optional[str] = None,
        wallet_address: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        争议交付
        
        Args:
            job_id: 作业ID
            reason: 争议原因
            evidence: 证据
            wallet_address: 争议者钱包地址
            
        Returns:
            争议结果
        """
        wallet = wallet_address or self.wallet_address
        if not wallet:
            raise ValidationError("需要提供钱包地址")
        
        data = {
            "disputer_wallet": wallet,
            "reason": reason
        }
        if evidence:
            data["evidence"] = evidence
        
        response = self._request("POST", f"/agent/jobs/{job_id}/dispute", data=data)
        return response
    
    # ============ 信誉相关方法 ============
    
    def get_reputation(self, wallet_address: Optional[str] = None) -> Reputation:
        """
        获取信誉分数
        
        Args:
            wallet_address: 钱包地址，如果为None则使用客户端配置的地址
            
        Returns:
            信誉对象
        """
        wallet = wallet_address or self.wallet_address
        if not wallet:
            raise ValidationError("需要提供钱包地址")
        
        response = self._request("GET", f"/agent/reputation/{wallet}")
        
        if "data" in response and "reputation" in response["data"]:
            return Reputation.from_api_dict(response["data"]["reputation"])
        elif "reputation" in response:
            return Reputation.from_api_dict(response["reputation"])
        else:
            return Reputation.from_api_dict(response)
    
    # ============ 工具方法 ============
    
    def test_connection(self) -> bool:
        """
        测试API连接
        
        Returns:
            连接是否成功
        """
        try:
            # 尝试获取作业列表，限制为1条
            self.get_jobs(limit=1)
            return True
        except Exception as e:
            print(f"连接测试失败: {str(e)}")
            return False
    
    def set_base_url(self, base_url: str):
        """
        设置新的基础URL
        
        Args:
            base_url: 新的API基础URL
        """
        self.base_url = base_url
        print(f"已更新基础URL: {base_url}")