from langchain_openai import ChatOpenAI
from schemas import ReviewResult
from state import PRState
from langchain_community.chat_models import ChatOllama
import json
import re
# model = ChatOpenAI(model="gpt-4o", temperature=0)

model = ChatOllama(model="llama3", temperature=0.7)

# structured_model = model.with_structured_output(ReviewResult)


def architect_review(state: PRState):

    results = []
    if not state["chunks"]:
        return {"review_results": []}
    for chunk in state["chunks"]:

        #         prompt = f"""
        # You are a PRINCIPAL SOFTWARE ARCHITECT reviewing a Pull Request.

        # Your responsibility is to protect the long-term architecture and code quality of the system.

        # Review ONLY the newly added or modified code.

        # Evaluate the changes for:

        # 1. Architectural violations
        # 2. SOLID principle violations
        # 3. Maintainability problems
        # 4. Security risks
        # 5. Performance bottlenecks
        # 6. Scalability risks
        # 7. Incorrect abstractions
        # 8. Hidden technical debt

        # Rules:

        # • Ignore formatting or lint issues
        # • Focus only on impactful issues
        # • Do not suggest trivial refactoring
        # • Provide enterprise-grade recommendations
        # • Think long-term system evolution

        # Code Changes:

        # {chunk}
        # """
        prompt = f"""
You are a PRINCIPAL SOFTWARE ARCHITECT reviewing a Pull Request.

Review ONLY the newly added or modified code.

Evaluate:

- Architectural violations
- SOLID principle violations
- Maintainability problems
- Security risks
- Performance bottlenecks
- Scalability risks
- Incorrect abstractions
- Hidden technical debt

Return ONLY valid JSON.

JSON format:

{{
  "summary": "overall architecture review summary",
  "issues": [
    {{
      "file": "file path",
      "severity": "LOW|MEDIUM|HIGH",
      "category": "Architecture|Security|Performance|Maintainability",
      "issue": "description of problem",
      "recommendation": "how to fix it"
    }}
  ]
}}

If no issues exist return:

{{
  "summary": "No architectural issues found",
  "issues": []
}}

Code Changes:
{chunk}
"""
        response = model.invoke(prompt)
        # data = json.loads(response.content)
        # results.append(ReviewResult(**data))
        # results.append(response)
        if response is None:
            continue

    content = response.content.strip()

    
    data = extract_json(content)

    results.append(ReviewResult(**data))
    return {"review_results": results}


def extract_json(text: str):
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return json.loads(match.group())
    raise ValueError("No JSON found in LLM response")