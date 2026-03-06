from langchain_openai import ChatOpenAI
from schemas import ReviewResult
from state import PRState

model = ChatOpenAI(model="gpt-4o", temperature=0)

structured_model = model.with_structured_output(ReviewResult)


def architect_review(state: PRState):

    results = []

    for chunk in state["chunks"]:

        prompt = f"""
You are a PRINCIPAL SOFTWARE ARCHITECT reviewing a Pull Request.

Your responsibility is to ensure the code follows enterprise architecture standards.

Review ONLY the NEW CODE changes.

Evaluate the code based on:

1 Code Quality
2 Architecture Design
3 SOLID principles
4 Security vulnerabilities
5 Performance issues
6 Scalability concerns
7 Maintainability
8 Testability

Guidelines:

• Focus ONLY on new changes
• Ignore formatting issues
• Ignore trivial issues
• Only highlight impactful architectural concerns
• Suggest enterprise-grade improvements

Return issues only if they are meaningful.

Code Changes:

{chunk}

"""

        response = structured_model.invoke(prompt)

        results.append(response)

    return {"review_results": results}
