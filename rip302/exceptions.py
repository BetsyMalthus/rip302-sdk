"""
RIP-302 SDK 异常类定义
"""

class RIP302Error(Exception):
    """RIP-302基础异常类"""
    pass

class APIError(RIP302Error):
    """API请求异常"""
    def __init__(self, message: str, status_code: int = None, response: dict = None):
        super().__init__(message)
        self.status_code = status_code
        self.response = response
    
    def __str__(self):
        if self.status_code:
            return f"APIError {self.status_code}: {super().__str__()}"
        return super().__str__()

class AuthenticationError(APIError):
    """认证异常"""
    pass

class JobNotFoundError(APIError):
    """作业未找到异常"""
    pass

class InsufficientBalanceError(APIError):
    """余额不足异常"""
    pass

class NetworkError(RIP302Error):
    """网络连接异常"""
    pass

class ValidationError(RIP302Error):
    """数据验证异常"""
    pass

class TimeoutError(RIP302Error):
    """请求超时异常"""
    pass

class ConfigurationError(RIP302Error):
    """配置异常"""
    pass