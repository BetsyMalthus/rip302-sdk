"""
RIP-302 Python SDK 基础使用示例
"""

import sys
import os

# 添加SDK路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rip302_sdk import AgentClient, Job, JobStatus

def main():
    """基础使用示例"""
    print("🤖 RIP-302 Python SDK 基础使用示例")
    print("=" * 60)
    
    # 1. 初始化客户端
    print("1. 初始化AgentClient...")
    
    # 使用默认配置（假设的API URL）
    client = AgentClient(
        base_url="https://api.rustchain.com",  # 假设的API URL
        api_key="your-api-key-here",  # 实际使用时替换
        wallet_address="your-wallet-address-here"  # 实际使用时替换
    )
    
    print(f"   基础URL: {client.base_url}")
    print(f"   钱包地址: {client.wallet_address}")
    print()
    
    # 2. 测试连接
    print("2. 测试API连接...")
    if client.test_connection():
        print("   ✅ 连接成功")
    else:
        print("   ⚠️ 连接失败，请检查API URL和网络连接")
        print("   注意：这是一个示例，实际API URL可能需要调整")
    print()
    
    # 3. 创建作业示例（不实际发送）
    print("3. 创建作业对象示例...")
    job = Job(
        id="",  # 创建时为空
        title="数据分析任务",
        description="分析用户行为数据并生成报告",
        creator_wallet=client.wallet_address or "0x123...",
        reward_amount=10.5,  # 10.5 RTC
        status=JobStatus.OPEN
    )
    
    print(f"   作业标题: {job.title}")
    print(f"   作业描述: {job.description[:50]}...")
    print(f"   奖励金额: {job.reward_amount} {job.reward_currency}")
    print(f"   状态: {job.status.value}")
    print()
    
    # 4. 获取作业列表示例
    print("4. 获取作业列表示例...")
    try:
        # 在实际使用中取消注释以下代码
        # jobs = client.get_jobs(status=JobStatus.OPEN, limit=5)
        # print(f"   找到 {len(jobs)} 个开放作业")
        # for i, job in enumerate(jobs):
        #     print(f"     {i+1}. {job.title[:30]}... - {job.reward_amount} RTC")
        print("   📝 实际API调用已注释，需要有效的API URL")
    except Exception as e:
        print(f"   错误: {str(e)}")
    print()
    
    # 5. 信誉查询示例
    print("5. 查询信誉分数示例...")
    try:
        # 在实际使用中取消注释以下代码
        # reputation = client.get_reputation()
        # print(f"   信誉分数: {reputation.score}")
        # print(f"   完成作业数: {reputation.completed_jobs}")
        # print(f"   总奖励: {reputation.total_reward_earned} RTC")
        print("   📝 实际API调用已注释，需要有效的API URL")
    except Exception as e:
        print(f"   错误: {str(e)}")
    print()
    
    # 6. 实际使用建议
    print("6. 实际使用建议:")
    print("   • 替换为实际的API URL和认证信息")
    print("   • 在生产环境中妥善保管API密钥")
    print("   • 添加适当的错误处理和重试机制")
    print("   • 在提交作业前确保钱包有足够余额")
    print("   • 定期检查API文档以了解更新")
    print()
    
    # 7. 快速开始代码片段
    print("7. 快速开始代码片段:")
    print("""
   # 基本配置
   client = AgentClient(
       base_url="https://api.rustchain.com",
       api_key="your-api-key",
       wallet_address="your-wallet-address"
   )
   
   # 获取开放作业
   open_jobs = client.get_jobs(status=JobStatus.OPEN)
   
   # 领取作业
   if open_jobs:
       job_to_claim = open_jobs[0]
       claimed_job = client.claim_job(job_to_claim.id)
       print(f"已领取作业: {claimed_job.title}")
       
       # 提交交付
       delivery_result = client.deliver_job(
           job_id=claimed_job.id,
           content="这是我的交付内容"
       )
       print("交付已提交")
   """)
    print()
    
    print("✅ 示例完成")
    print("📚 更多示例请查看 examples/ 目录")
    print("🔧 SDK源码请查看 rip302/ 目录")

if __name__ == "__main__":
    main()