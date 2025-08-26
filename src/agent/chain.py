'''
- Using chat messages as our graph state
- Using chat models in graph nodes
- Binding tools to our chat model
- executing tool calls in graph nodes
'''

'''
Chat models can use messages, which capture different roles within a conversation. 

Each message can be supplied with a few things:
- Content- content of the message
- name- optionally,a message author
- response_metadata- optionally, a dict of metadata
'''

from pprint import pprint
from langchain_core.messages import HumanMessage, AIMessage

messages= [AIMessage(content=f"A Large Language Model that doesnot hallucinate!!",name="Model")]
messages.append(HumanMessage(content=f"Yes, that's correct.",name="Brok"))
messages.append(AIMessage(content=f"Great! I am going to guide you to the way to generate a non-hallucinating model.",name="model"))
messages.append(HumanMessage(content=f"Name that thing something relevant and make it step-by-step",name="Brok"))

# for m in messages:
#     m.pretty_print()
    
# Chat Models

"""
Chat models can use a sequence of messages as input and support message types
"""

import os
from dotenv import load_dotenv
load_dotenv()

GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")

from langchain_google_genai import ChatGoogleGenerativeAI

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")

#print(llm.invoke(messages))

# Tools
'''
tools are useful whenever we want a model to interact with external systems.

External systems often require a particular input schema or payload rather than natural language.


'''

def multiply(a:int,b:int)->int:
    '''
    Multiply a and b
    Args:
    a: first int
    b: second int
    '''
    return a*b

llm_with_tool=llm.bind_tools([multiply])

tool_call=llm_with_tool.invoke([HumanMessage(content=f"What is 7 times 90",name="Brok")])

#print(tool_call.tool_calls)

# Using message as a state
from typing import TypedDict
from langchain_core.messages import AnyMessage
class MesaageState(TypedDict):
    messages:list[AnyMessage]
    
# Reducers

'''
Each node will return a new value for our state key messages.
But this new value will override the prior messages value.
We want to append messages to our messages state key.
We  can use reducer functions to address this. Reducers are key 
to understanding how updates from nodes are applied to the State. 
Each key in the state has its own independent reducer function.
If no reducer function is explicitly specified then it is assumed 
that all updates to that key should override it.
'''

'''
To append messages we can use the pre-built add_messages reducer.

'''

from typing import Annotated

from langgraph.graph.message import add_messages

class MessagesState(TypedDict):
    messages:Annotated[list[AnyMessage],add_messages]
    
from langgraph.graph import MessagesState

class MessagesState(MessagesState):
    pass

initial_messages=[AIMessage(content="Hello! How may I assist you?",name="Model"),HumanMessage(content="I'm looking for information on transformers",name="Brok")]
new_message=AIMessage(content="Sure, I can give you everything about the topic you asked. Any specific topic you are interested in?",name="Model")
#print(add_messages(initial_messages,new_message))

def tool_calling_llm(state:MessagesState):
    return {"messages":[llm_with_tool.invoke(state["messages"])]}
from langgraph.graph import StateGraph,START,END
builder=StateGraph(MessagesState)
builder.add_node("tool_calling_llm",tool_calling_llm)
builder.add_edge(START,"tool_calling_llm")
builder.add_edge("tool_calling_llm",END)
graph=builder.compile()

messages=graph.invoke({"messages":HumanMessage(content="Hello!")})
# for m in messages['messages']:
#     m.pretty_print()
messages = graph.invoke({"messages": HumanMessage(content="Multiply 70 and 90")})
# for m in messages['messages']:
#     m.pretty_print()