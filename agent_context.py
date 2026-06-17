from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.tools import ToolRuntime, tool
from langchain_ollama import ChatOllama


# ============================================================
# PARTIE 1 : Définir une classe de contexte structurée
# ============================================================

@dataclass
class ColourContext:
    favourite_colour: str = "blue"
    least_favourite_colour: str = "yellow"


model = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# ============================================================
# PARTIE 2 : Agent sans tool pour lire le contexte
# ============================================================

agent_without_tools = create_agent(
    model=model,
    context_schema=ColourContext
)

response = agent_without_tools.invoke(
    {"messages": [HumanMessage(content="What is my favourite colour?")]},
    context=ColourContext()
)

print("PARTIE 2 : Agent sans contexte accessible")
print(response["messages"][-1].content)


# ============================================================
# PARTIE 3 : Agent avec contexte
# ============================================================

@tool
def get_favourite_colour(runtime: ToolRuntime) -> str:
    """Get the favourite colour of the user"""
    return runtime.context.favourite_colour


@tool
def get_least_favourite_colour(runtime: ToolRuntime) -> str:
    """Get the least favourite colour of the user"""
    return runtime.context.least_favourite_colour


agent_with_context = create_agent(
    model=model,
    tools=[get_favourite_colour, get_least_favourite_colour],
    context_schema=ColourContext
)

response = agent_with_context.invoke(
    {"messages": [HumanMessage(content="What is my favourite colour?")]},
    context=ColourContext()
)

print("\nPARTIE 3 : Agent avec contexte")
print(response["messages"][-1].content)


# ============================================================
# PARTIE 4 : Changement de contexte
# ============================================================

response = agent_with_context.invoke(
    {"messages": [HumanMessage(content="What is my favourite colour?")]},
    context=ColourContext(favourite_colour="green")
)

print("\nPARTIE 4 : Changement de contexte")
print(response["messages"][-1].content)
