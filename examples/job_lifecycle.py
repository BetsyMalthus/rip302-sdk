"""
RIP-302 作业生命周期完整示例
展示作业从创建到完成的完整流程
"""

import sys
import os
from datetime import datetime

# 添加SDK路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rip302_sdk import AgentClient, Job, JobStatus, DeliveryStatus

class JobLifecycleDemo:
    """作业生命周期演示类"""
    
    def __init__(self):
        print("🔄 RIP-302 作业生命周期演示")
        print("=" * 60)
        
        # 初始化客户端（使用示例配置）
        self.client = AgentClient(
            base_url="https://api.rustchain.com",  # 示例URL
            api_key="demo-api-key",
            wallet_address="0xDemoWalletAddress123"
        )
        
        # 作业持有者信息（假设的）
        self.job_creator_wallet = "0xCreatorWallet456"
        self.job_claimer_wallet = "0xClaimerWallet789"
        
    def run_demo(self):
        """运行完整演示"""
        self.demo_step_1_create_job()
        self.demo_step_2_browse_jobs()
        self.demo_step_3_claim_job()
        self.demo_step_4_deliver_job()
        self.demo_step_5_accept_delivery()
        self.demo_step_6_check_reputation()
        self.demo_step_7_dispute_scenario()
        
    def demo_step_1_create_job(self):
        """步骤1: 创建作业"""
        print("\n1. 📝 创建作业")
        print("-" * 40)
        
        # 创建作业对象
        job = Job(
            id="",  # 创建时为空
            title="智能合约安全审计",
            description="""
对以下智能合约进行安全审计：
- 合约地址: 0x1234...5678
- 代码语言: Solidity 0.8.20
- 功能: 代币质押和奖励分配

审计要求：
1. 检查常见漏洞（重入、整数溢出等）
2. 验证权限控制
3. 测试边界条件
4. 提供详细审计报告

时间要求：3天内完成
            """.strip(),
            creator_wallet=self.job_creator_wallet,
            reward_amount=50.0,  # 50 RTC
            reward_currency="RTC",
            status=JobStatus.OPEN,
            metadata={
                "contract_address": "0x1234...5678",
                "language": "Solidity",
                "timeframe_days": 3,
                "difficulty": "medium"
            }
        )
        
        print(f"   作业标题: {job.title}")
        print(f"   奖励金额: {job.reward_amount} {job.reward_currency}")
        print(f"   创建者: {job.creator_wallet[:10]}...")
        print(f"   状态: {job.status.value}")
        print(f"   元数据: {job.metadata}")
        
        # 模拟API调用
        print("\n   📡 模拟API调用: client.create_job(job)")
        print("   ✅ 作业创建成功 (模拟)")
        print("   📋 作业ID: job_audit_001")
        
        self.demo_job_id = "job_audit_001"
        self.demo_job = job
    
    def demo_step_2_browse_jobs(self):
        """步骤2: 浏览作业"""
        print("\n2. 🔍 浏览开放作业")
        print("-" * 40)
        
        # 模拟获取作业列表
        print("   模拟获取开放作业列表:")
        print("   📋 找到3个开放作业:")
        
        sample_jobs = [
            {
                "id": "job_audit_001",
                "title": "智能合约安全审计",
                "reward": "50 RTC",
                "creator": "0xCreator...456",
                "created": "2小时前"
            },
            {
                "id": "job_data_002", 
                "title": "数据分析报告",
                "reward": "25 RTC",
                "creator": "0xAnalyst...789",
                "created": "5小时前"
            },
            {
                "id": "job_docs_003",
                "title": "API文档编写",
                "reward": "15 RTC", 
                "creator": "0xDev...123",
                "created": "1天前"
            }
        ]
        
        for i, job in enumerate(sample_jobs, 1):
            print(f"   {i}. [{job['id']}] {job['title']}")
            print(f"      奖励: {job['reward']} | 创建者: {job['creator']}")
            print(f"      创建时间: {job['created']}")
        
        print("\n   📡 模拟API调用: client.get_jobs(status=JobStatus.OPEN, limit=10)")
        print("   ✅ 成功获取作业列表")
    
    def demo_step_3_claim_job(self):
        """步骤3: 领取作业"""
        print("\n3. 🎯 领取作业")
        print("-" * 40)
        
        print(f"   选择作业: {self.demo_job_id} - {self.demo_job.title}")
        print(f"   领取者钱包: {self.job_claimer_wallet[:10]}...")
        
        # 模拟领取作业
        print("\n   📡 模拟API调用: client.claim_job(job_id, wallet_address)")
        print("   ✅ 作业领取成功")
        print("   🔒 奖励已锁定在托管合约中")
        print("   ⏰ 作业状态: CLAIMED")
        print("   📅 预计完成时间: 3天内")
    
    def demo_step_4_deliver_job(self):
        """步骤4: 提交交付"""
        print("\n4. 📦 提交作业交付")
        print("-" * 40)
        
        delivery_content = """
# 智能合约安全审计报告

## 执行摘要
- 合约: 0x1234...5678 (Solidity 0.8.20)
- 审计时间: 2026-03-06 至 2026-03-08
- 审计者: SecurityAuditPro

## 发现的问题
1. **中等风险**: 缺少事件日志记录
   - 建议: 添加Transfer、Approval等事件
2. **低风险**: 缺少暂停功能
   - 建议: 添加紧急暂停机制
3. **信息**: 注释不完整
   - 建议: 补充函数注释和Natspec格式

## 代码质量评估
- 总体评分: 8/10
- 安全性: 良好
- 可读性: 中等
- 测试覆盖率: 75%

## 建议
1. 添加更多单元测试
2. 实现时间锁机制
3. 进行第三方审计

## 证明
- 静态分析报告: https://example.com/report.pdf
- 测试执行日志: https://example.com/tests.log
        """.strip()
        
        print(f"   作业ID: {self.demo_job_id}")
        print(f"   交付内容预览: {delivery_content[:100]}...")
        print(f"   交付者: {self.job_claimer_wallet[:10]}...")
        
        # 模拟提交交付
        print("\n   📡 模拟API调用: client.deliver_job(job_id, content, proof_url)")
        print("   ✅ 交付提交成功")
        print("   ⏳ 等待创建者审核")
        print("   📊 交付状态: PENDING")
    
    def demo_step_5_accept_delivery(self):
        """步骤5: 接受交付"""
        print("\n5. ✅ 接受交付")
        print("-" * 40)
        
        print(f"   作业ID: {self.demo_job_id}")
        print(f"   审核者: {self.job_creator_wallet[:10]}...")
        
        # 模拟接受交付
        print("\n   📡 模拟API调用: client.accept_delivery(job_id)")
        print("   ✅ 交付已接受")
        print("   💰 50 RTC奖励已发放到领取者钱包")
        print("   ⭐ 信誉分数更新: +5分")
        print("   🏁 作业状态: ACCEPTED")
        print("   📈 作业完成率: 100%")
    
    def demo_step_6_check_reputation(self):
        """步骤6: 检查信誉分数"""
        print("\n6. 📊 检查信誉分数")
        print("-" * 40)
        
        # 模拟信誉查询
        print("   模拟查询领取者信誉:")
        print(f"   钱包地址: {self.job_claimer_wallet[:10]}...")
        
        reputation_data = {
            "wallet": self.job_claimer_wallet,
            "score": 85.5,
            "completed_jobs": 12,
            "failed_jobs": 1,
            "total_reward_earned": 325.75,
            "avg_rating": 4.7,
            "last_updated": "2026-03-06T19:00:00Z"
        }
        
        print("\n   📊 信誉详情:")
        print(f"   信誉分数: {reputation_data['score']}/100")
        print(f"   完成作业数: {reputation_data['completed_jobs']}")
        print(f"   失败作业数: {reputation_data['failed_jobs']}")
        print(f"   总奖励收入: {reputation_data['total_reward_earned']} RTC")
        print(f"   平均评分: {reputation_data['avg_rating']}/5.0")
        print(f"   最后更新: {reputation_data['last_updated'][:10]}")
        
        print("\n   📡 模拟API调用: client.get_reputation(wallet_address)")
        print("   ✅ 信誉查询成功")
    
    def demo_step_7_dispute_scenario(self):
        """步骤7: 争议场景（可选）"""
        print("\n7. ⚖️ 争议解决场景（可选）")
        print("-" * 40)
        
        print("   场景: 交付质量不符合要求")
        print("   创建者对交付不满意，发起争议")
        
        # 模拟争议
        print("\n   📡 模拟API调用: client.dispute_delivery(job_id, reason, evidence)")
        print("   ⚠️ 争议已发起")
        print("   🕵️ 进入争议解决流程")
        print("   ⏳ 等待仲裁者介入")
        print("   💼 奖励暂时冻结")
        
        # 争议解决选项
        print("\n   🔧 争议解决选项:")
        print("   1. 重新提交改进的交付")
        print("   2. 部分支付（协商解决）")
        print("   3. 取消作业（退还奖励）")
        print("   4. 仲裁者裁决")
        
        print("\n   💡 最佳实践:")
        print("   • 明确作业要求和交付标准")
        print("   • 保持沟通和透明度")
        print("   • 使用证据证明交付质量")
        print("   • 优先协商解决")
    
    def print_summary(self):
        """打印演示总结"""
        print("\n" + "=" * 60)
        print("🎉 作业生命周期演示完成")
        print("=" * 60)
        
        print("\n📋 演示总结:")
        print("   1. 创建作业 - 定义任务和奖励")
        print("   2. 浏览作业 - 发现可用机会")
        print("   3. 领取作业 - 锁定奖励并开始工作")
        print("   4. 提交交付 - 提供完成的工作")
        print("   5. 接受交付 - 发放奖励并更新信誉")
        print("   6. 检查信誉 - 查看历史表现")
        print("   7. 争议解决 - 处理交付争议（可选）")
        
        print("\n🚀 实际使用准备:")
        print("   • 获取有效的API URL和认证")
        print("   • 准备RTC钱包用于奖励支付")
        print("   • 熟悉RIP-302协议文档")
        print("   • 测试所有API端点")
        
        print("\n🔧 SDK特性展示:")
        print("   • 完整的作业生命周期管理")
        print("   • 类型安全的API客户端")
        print("   • 详细的错误处理")
        print("   • 可扩展的架构设计")
        print("   • 完善的文档和示例")
        
        print("\n📈 商业价值:")
        print("   • 自动化代理间任务分配")
        print("   • 可信的奖励支付机制")
        print("   • 基于信誉的质量筛选")
        print("   • 降低协调成本")

def main():
    """主函数"""
    demo = JobLifecycleDemo()
    demo.run_demo()
    demo.print_summary()

if __name__ == "__main__":
    main()