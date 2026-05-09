# LegacyMind – 多 Agent 遗留系统现代化引擎

基于多 Agent 协作 + 长链推理的自动化代码重构工具。自动分析老单体系统，发现业务边界，生成微服务拆分方案并验证。

## 快速开始

```bash
pip install -r requirements.txt
cp .env.example .env   # 填入你的 OPENAI_API_KEY
python main.py --repo ./tests/sample_code