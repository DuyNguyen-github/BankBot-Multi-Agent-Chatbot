from typing import TypedDict, List


class AgentState(TypedDict):
    query: str
    last_agent_response: str
    last_agent: str
    tool_obervations: List[str]
    num_steps: int
    user_location: str
from typing import TypedDict
class AgentState(TypedDict,total=False):
 query:str
 answer:str
