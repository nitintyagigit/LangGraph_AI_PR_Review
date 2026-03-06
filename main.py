# from graph import build_graph

# import warnings
# warnings.filterwarnings("ignore")
# graph = build_graph()
# initial_State = {
#     "pr_url": "https://patch-diff.githubusercontent.com/raw/langchain-ai/langchain/pull/1.diff"
# }
# result = graph.invoke(initial_State)

# print(result["review_comments"])
from graph import build_graph
from azure.post_pr_comment import post_comment

graph = build_graph()

pr_id = "123"
initial_State={
        "pr_id": pr_id
    }
result = graph.invoke(initial_State
    
)
comment = "\n\n".join(result["issues"])
post_comment(pr_id, comment)

print("Review posted successfully")