from langgraph.graph import START,END, StateGraph
from typing import Annotated, TypedDict
from langchain_core.messages import HumanMessage
from langchain_core.messages import AnyMessage
from langchain_ollama import ChatOllama
from langgraph.graph.message import add_messages
import asyncio
from mcp_client import load_tools
from langchain_core.messages import ToolMessage


class ChatState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]


llm = ChatOllama(
    model="qwen3",
    temperature=0,
)



def make_call_model(llm_with_tools):
    async def call_model(state: ChatState):
        response = await llm_with_tools.ainvoke(state["messages"])
        return {"messages": [response]}

    return call_model


def make_execute_tool(tools):
    async def execute_tool(state: ChatState):
        last_message = state["messages"][-1]
        tool_messages = []

        for tool_call in last_message.tool_calls:
            tool = next(
                tool for tool in tools
                if tool.name == tool_call["name"]
            )

            result = await tool.ainvoke(tool_call["args"])

            tool_messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call["id"],
                    name=tool_call["name"],
                )
            )

        return {"messages": tool_messages}

    return execute_tool

def route_after_model(state: ChatState):
    last_message = state["messages"][-1]

    if last_message.tool_calls:
        return "execute_tool"

    return "finish"

async def build_workflow():
    tools = await load_tools()
    llm_with_tools = llm.bind_tools(tools)
    
    graph = StateGraph(ChatState)

    graph.add_node("call_model", make_call_model(llm_with_tools))
    graph.add_node("execute_tool", make_execute_tool(tools))

    graph.add_edge(START, "call_model")

    graph.add_conditional_edges(
        "call_model",
        route_after_model,
        {
            "execute_tool": "execute_tool",
            "finish": END,
        },
    )

    graph.add_edge("execute_tool", "call_model")

    workflow = graph.compile()
    return workflow

async def main():
    
    workflow = await build_workflow()

    question = input("Enter your question: ")
    result = await workflow.ainvoke(
        {"messages": [HumanMessage(content=question)]}
    )

    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())



