import os
from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage
from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from .tools import TOOLS
import json

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], lambda a, b: a + b]

try:
    llm = ChatGroq(model="gemma2-9b-it", temperature=0)
    llm_with_tools = llm.bind_tools(TOOLS)

    def call_model(state):
        messages = state["messages"]
        response = llm_with_tools.invoke(messages)
        return {"messages": [response]}

    # Support for both older and newer LangGraph versions
    try:
        from langgraph.prebuilt import ToolNode
        action_node = ToolNode(TOOLS)
    except ImportError:
        from langgraph.prebuilt import ToolExecutor, ToolInvocation
        tool_executor = ToolExecutor(TOOLS)
        def action_node(state):
            messages = state["messages"]
            last_message = messages[-1]
            action = ToolInvocation(
                tool=last_message.additional_kwargs["tool_calls"][0]["function"]["name"],
                tool_input=json.loads(last_message.additional_kwargs["tool_calls"][0]["function"]["arguments"]),
            )
            response = tool_executor.invoke(action)
            tool_message = ToolMessage(
                content=str(response), name=action.tool, tool_call_id=last_message.additional_kwargs["tool_calls"][0]["id"]
            )
            return {"messages": [tool_message]}

    def should_continue(state):
        messages = state["messages"]
        last_message = messages[-1]
        
        # New LangChain tool calling attribute
        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            return "continue"
            
        # Old additional_kwargs way
        if not hasattr(last_message, "additional_kwargs") or "tool_calls" not in last_message.additional_kwargs or not last_message.additional_kwargs["tool_calls"]:
            return "end"
        return "continue"

    workflow = StateGraph(AgentState)
    workflow.add_node("agent", call_model)
    workflow.add_node("action", action_node)
    workflow.set_entry_point("agent")
    workflow.add_conditional_edges(
        "agent",
        should_continue,
        {
            "continue": "action",
            "end": END
        }
    )
    workflow.add_edge("action", "agent")

    app_agent = workflow.compile()
except Exception as e:
    app_agent = None
    print(f"Warning: Could not initialize LangGraph agent: {e}")
