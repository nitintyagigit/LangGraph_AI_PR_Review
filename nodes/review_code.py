# from langchain_openai import ChatOpenAI
# from state import PRState
# #from langchain_community.chat_models import ChatOllama
# from langchain_ollama import ChatOllama

# #llm = ChatOpenAI(model="gpt-4o")
# #llm = ChatOllama(model="llama3", temperature=0.7) 
# llm = ChatOpenAI(
#     model="",
#     api_key="",
#     base_url="",
#     temperature=0.7,
# )


# def review_code(state: PRState):

#     comments = []

#     for file in state["files"]:

#         prompt = f"""
#         You are a senior software engineer.

#         Review the following code change.

#         Identify:
#         - Bugs
#         - Security issues
#         - Performance problems
#         - Bad coding practices

#         Code:
#         {file}
#         """

#         response = llm.invoke(prompt)

#         comments.append(response.content)

#     return {"review_comments": comments}
