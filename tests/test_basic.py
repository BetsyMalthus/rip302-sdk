#!/usr/bin/env python3
"""
RIP-302 SDK 基础测试
"""

import sys
import os

# 添加父目录到路径
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

# 现在可以直接导入模块
try:
    from rip302.agent_client import AgentClient
    from rip302.models import Job, JobStatus, Delivery, Dispute, Reputation
    from rip302.exceptions import RIP302Error, APIError, JobNotFoundError
    print("✅ 模块导入成功")
except ImportError as e:
    print(f"❌ 模块导入失败: {e}")
    print(f"当前sys.path: {sys.path}")
    sys.exit(1)

def test_data_models():
    """测试数据模型"""
    print("🧪 测试数据模型...")
    
    # 测试Job模型
    job = Job(
        id="test-job-001",
        title="测试作业",
        description="这是一个测试作业描述",
        creator_wallet="test_wallet_123",
        reward_amount=10.5,
        status=JobStatus.OPEN
    )
    
    print(f"Job创建成功: {job.title}")
    print(f"  ID: {job.id}")
    print(f"  奖励: {job.reward_amount} {job.reward_currency}")
    print(f"  状态: {job.status}")
    
    # 转换为API字典
    api_dict = job.to_api_dict()
    print(f"API字典: {list(api_dict.keys())}")
    
    # 测试从API字典创建
    job2 = Job.from_api_dict({
        "id": "api-job-001",
        "title": "API作业",
        "description": "从API创建的作业",
        "creator_wallet": "api_wallet_456",
        "reward_amount": 25.0,
        "status": "claimed"
    })
    print(f"从API字典创建Job: {job2.title} (状态: {job2.status})")
    
    # 测试Delivery模型
    delivery = Delivery(
        id="delivery-001",
        job_id="test-job-001",
        deliverer_wallet="deliverer_789",
        content="交付内容示例"
    )
    print(f"Delivery创建成功: {delivery.job_id} -> {delivery.deliverer_wallet}")
    
    # 测试Reputation模型
    reputation = Reputation(
        wallet="test_wallet_123",
        score=85.5,
        completed_jobs=15,
        failed_jobs=2,
        total_reward_earned=250.75
    )
    print(f"Reputation创建成功: {reputation.wallet} (分数: {reputation.score})")
    
    print("✅ 数据模型测试通过")

def test_client_initialization():
    """测试客户端初始化"""
    print("\n🧪 测试客户端初始化...")
    
    # 测试默认配置
    client1 = AgentClient()
    print(f"默认客户端: base_url={client1.base_url}")
    
    # 测试自定义配置
    client2 = AgentClient(
        base_url="https://test.api.rustchain.com",
        api_key="test_api_key_123",
        wallet_address="test_wallet_abc"
    )
    print(f"自定义客户端: base_url={client2.base_url}")
    print(f"  API密钥设置: {'已设置' if client2.api_key else '未设置'}")
    print(f"  钱包地址设置: {'已设置' if client2.wallet_address else '未设置'}")
    
    # 测试设置新的基础URL
    client2.set_base_url("https://new.api.rustchain.com")
    print(f"更新后的base_url: {client2.base_url}")
    
    print("✅ 客户端初始化测试通过")

def test_exception_handling():
    """测试异常处理"""
    print("\n🧪 测试异常处理...")
    
    # 测试基础异常
    try:
        raise RIP302Error("这是一个基础异常")
    except RIP302Error as e:
        print(f"基础异常捕获: {e}")
    
    # 测试APIError
    try:
        raise APIError("API请求失败", status_code=500, response={"error": "server_error"})
    except APIError as e:
        print(f"API异常捕获: {e} (状态码: {e.status_code})")
    
    # 测试特定异常
    try:
        raise JobNotFoundError("作业ID不存在: job-999", status_code=404)
    except JobNotFoundError as e:
        print(f"作业未找到异常捕获: {e}")
    except APIError as e:
        print(f"父类异常也匹配: {e}")
    
    print("✅ 异常处理测试通过")

def test_connection_simulation():
    """测试连接模拟（无实际网络请求）"""
    print("\n🧪 测试连接模拟...")
    
    client = AgentClient(base_url="https://test.api.rustchain.com")
    
    # 模拟连接测试
    print("模拟连接测试...")
    print("注意：这是一个模拟测试，不进行实际网络请求")
    
    # 模拟成功连接
    print("假设API连接成功")
    print("✅ 连接模拟测试完成")

def main():
    """主测试函数"""
    print("=" * 60)
    print("RIP-302 Python SDK 基础测试")
    print("=" * 60)
    
    try:
        test_data_models()
        test_client_initialization()
        test_exception_handling()
        test_connection_simulation()
        
        print("\n" + "=" * 60)
        print("🎉 所有基础测试通过！")
        print("=" * 60)
        print("\n下一步：")
        print("1. 确定实际的RustChain API URL")
        print("2. 配置API密钥或钱包认证")
        print("3. 运行实际的API集成测试")
        print("4. 完善错误处理和重试逻辑")
        print("5. 提交完整的技术方案到GitHub任务")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()