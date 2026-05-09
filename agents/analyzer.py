import ast
from pathlib import Path
from typing import Dict, Any
from core.intermediate_repr import IntermediateRepr
from utils.static_analyzer import StaticAnalyzer

class AnalyzerAgent:
    def __init__(self, kg, mq):
        self.kg = kg
        self.mq = mq
        self.analyzer = StaticAnalyzer()

    async def analyze(self, repo_path: Path) -> str:
        # 构建调用图、数据流等
        call_graph = self.analyzer.build_call_graph(repo_path)
        god_classes = self.analyzer.find_god_classes(call_graph)
        cycles = self.analyzer.find_cycles(call_graph)

        ir = IntermediateRepr(
            call_graph=call_graph,
            metrics={"god_classes": god_classes, "cycles": cycles},
            repo_root=str(repo_path)
        )
        # 压缩为字符串表示
        return ir.to_compressed_string()

    async def refine_with_feedback(self, old_ir: str, logs: str) -> str:
        # 用失败日志增强IR
        # 实际实现中会调用大模型重写
        return old_ir + f"\n# FEEDBACK: {logs[:200]}"