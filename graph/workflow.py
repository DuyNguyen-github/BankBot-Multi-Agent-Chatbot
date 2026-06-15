"""Build a LangGraph StateGraph that wires MainAgent and LoanAgent."""
from langgraph.graph import StateGraph, END
from graph.state import AgentState
from typing import Callable


def build_workflow(main_agent, loan_agent) -> StateGraph:
    """Constructs and returns a compiled StateGraph.

    main_agent and loan_agent must expose a `call(state)` method that accepts
    and returns state dicts.
    """
    workflow_m = StateGraph(state_schema=AgentState)

    def call_agent_main(state: AgentState):
        return main_agent.call(state)

    def call_agent_loan(state: AgentState):
        if loan_agent is None:
            return state
        return loan_agent.call(state)

    def call_tools(state: AgentState):
        # The main agent's response will be parsed by the graph executor
        # Tools are executed by the main_agent.call_tool in notebook; here we
        # simply return state and expect agent nodes to call tools directly.
        return state

    def should_continue(state: AgentState) -> str:
        response = state.get("last_agent_response", "").upper()
        if "ANSWER" in response:
            return "end"
        if "ACTION" in response:
            return "continue"
        if "HANDOFF" in response:
            return "handoff"
        return "end"

    def which_agents(state: AgentState) -> str:
        return state.get("last_agent", "")

    workflow_m.add_node("agent_main", call_agent_main)
    workflow_m.add_node("agent_loan", call_agent_loan)
    workflow_m.add_node("tools", call_tools)

    workflow_m.set_entry_point("agent_main")

    workflow_m.add_conditional_edges(
        "agent_main",
        should_continue,
        {
            "continue": "tools",
            "handoff": "agent_loan",
            "end": END,
        },
    )

    workflow_m.add_conditional_edges(
        "agent_loan",
        should_continue,
        {
            "continue": "tools",
            "handoff": "agent_main",
            "end": END,
        },
    )

    workflow_m.add_conditional_edges(
        "tools",
        which_agents,
        {"agent_main": "agent_main", "agent_loan": "agent_loan"},
    )

    return workflow_m.compile()
class DummyGraph:
 def invoke(self,state):
  state['answer']='BankBot response: '+state.get('query','')
  return state

graph=DummyGraph()
