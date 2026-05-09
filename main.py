import asyncio
import argparse
from pathlib import Path
from dotenv import load_dotenv
from agents.analyzer import AnalyzerAgent
from agents.domain import DomainAgent
from agents.validator import ValidatorAgent
from agents.migration import MigrationAgent
from agents.qa import QAAgent
from agents.evaluator import EvaluatorAgent
from core.message_queue import MessageQueue
from core.knowledge_graph import KnowledgeGraph

load_dotenv()

async def main(repo_path: str):
    kg = KnowledgeGraph()
    mq = MessageQueue()
    # 初始化 agents
    analyzer = AnalyzerAgent(kg, mq)
    domain = DomainAgent(kg, mq)
    validator = ValidatorAgent(kg, mq)
    migration = MigrationAgent(kg, mq)
    qa = QAAgent(kg, mq)
    evaluator = EvaluatorAgent(kg, mq)

    # 阶段1: 分析
    print("[*] Analyzer: static scanning...")
    ir = await analyzer.analyze(Path(repo_path))
    print(f"    → IR size: {len(ir)} chars")

    # 阶段2: 边界辩论
    print("[*] Domain + Validator: debating bounded contexts...")
    split_plan = await domain.propose_splits(ir)
    for _ in range(3):
        valid = await validator.validate(split_plan, ir)
        if valid["is_valid"]:
            break
        split_plan = await domain.refine(split_plan, valid["issues"])
    print(f"    → Final plan: {len(split_plan.services)} services")

    # 阶段3: 生成代码
    print("[*] Migration: generating PR...")
    pr = await migration.generate_pr(split_plan, ir)
    # 模拟PR存储
    (Path("outputs") / "pr_20250101.patch").write_text(pr)

    # 阶段4: 测试验证
    print("[*] QA: running tests...")
    test_result = await qa.run_tests(pr, Path(repo_path))
    if not test_result.passed:
        print("[!] Tests failed, triggering reflection loop...")
        # 简化的反思循环
        refined_ir = await analyzer.refine_with_feedback(ir, test_result.logs)
        new_pr = await migration.generate_pr(split_plan, refined_ir)
        test_result = await qa.run_tests(new_pr, Path(repo_path))

    # 阶段5: 评估
    await evaluator.report()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True)
    args = parser.parse_args()
    asyncio.run(main(args.repo))