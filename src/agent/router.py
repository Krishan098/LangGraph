# Router

'''
chat model routes between a direct response or a tool call based upon the user input.

1. Add a node that will call our tool
2. Add a conditional edge that will look at the chat model output and route to our tool calling node or simply end if no tool call is performed.
'''

from dotenv import load_dotenv
load_dotenv()
import os

GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")

from langchain_google_genai import ChatGoogleGenerativeAI

def multiply(a:float,b:float)->float:
    """
    returns the product of 2 numbers a and b.
    
    Args:
    a: first float
    b: second float
    """
    return a*b
llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
llm_with_tools=llm.bind_tools([multiply])

from langgraph.graph import StateGraph, START,END,MessagesState
from langgraph.prebuilt import ToolNode,tools_condition
def tool_calling_llm(state:MessagesState):
    return{"messages":[llm_with_tools.invoke(state["messages"])]}

builder=StateGraph(MessagesState)
builder.add_node("tool_calling_llm",tool_calling_llm)
builder.add_node("tools",ToolNode([multiply]))
builder.add_edge(START,"tool_calling_llm")
builder.add_conditional_edges(
    "tool_calling_llm",
    tools_condition
)
builder.add_edge("tools",END)
graph=builder.compile()
from pprint import pprint
from langchain_core.messages import HumanMessage
messages=[HumanMessage(content="Hello, what is 2 multiplied by 2?")]
messages=graph.invoke({"messages":messages})
for m in messages['messages']:
    m.pretty_print()