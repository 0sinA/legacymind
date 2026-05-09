from openai import AsyncOpenAI
import os

class DomainAgent:
    def __init__(self, kg, mq):
        self.client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.kg = kg

    async def propose_splits(self, ir: str):
        prompt = f"""You are a domain expert given a compressed intermediate representation of a legacy monolith.
Propose 2-4 bounded context splits. Output JSON with key "services": list of dicts with "name" and "classes_included".
IR: {ir[:3000]}...
"""
        resp = await self.client.chat.completions.create(
            model="gpt-4-turbo",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        plan = json.loads(resp.choices[0].message.content)
        # 存储到知识图谱
        self.kg.set("split_plan", plan)
        return plan

    async def refine(self, old_plan, issues: list):
        prompt = f"""Refine the split plan based on validation issues:
Old plan: {json.dumps(old_plan)}
Issues: {json.dumps(issues)}
Return new plan as JSON.
"""
        resp = await self.client.chat.completions.create( ... )
        return json.loads(resp.choices[0].message.content)