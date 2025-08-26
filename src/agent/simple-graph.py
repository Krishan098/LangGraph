
# Graph with 3 nodes and one conditional edge

'''
State serves as the input schema for all nodes and edges in the graph.
'''

from typing import TypedDict
class State(TypedDict):
    graph_state:str
    
'''
Nodes are just python functions.
The first positional argument is the state.
Each node can access the key, graph_state with state['graph_state']
'''
def node_1(state):
    print("---Node 1---")
    return {"graph_state":state['graph_state']+'I am'}

def node_2(state):
    print("---Node2---")
    return {"graph_state":state['graph_state']+' happy!'}

def node_3(state):
    print("---Node 3---")
    return {'graph_state':state['graph_state']+' sad!'}

'''
Edges connect the nodes.

Normal edges are used if you want to always go from node_1 to node_2.

Conditional Edges are used if we want to optionally route between nodes.
'''
from typing import Literal
import random
def decide_mood(state)->Literal["node_2","node_3"]:
    user_input=state['graph_state']
    if random.random()<0.5:
        return "node_2"
    return "node_3"

'''
We use the START Node, a special node that sends user input to the graph, to indicate where to start our graph.

The END node is a special node that represents a terminal node.
'''
from langgraph.graph import StateGraph, START, END

builder=StateGraph(State)

builder.add_node("node_1",node_1)
builder.add_node("node_2",node_2)
builder.add_node("node_3",node_3)

builder.add_edge(START,"node_1")
builder.add_conditional_edges("node_1",decide_mood)
builder.add_edge("node_2",END)
builder.add_edge("node_3",END)

graph=builder.compile()

# Graph Invocation

'''
invoke is one of the standard methods in this interface.

When invoke is called , the graph starts execution from the START node.

The execution continues until it reaches the END node.
'''

#(graph.invoke({"graph_state":"Hi, this is XXZ."}))