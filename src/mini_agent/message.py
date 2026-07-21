from dataclasses import dataclass, field
from typing import Literal, Optional, List, Dict

@dataclass
class ToolCall:
    id: str
    name: str
    arguments: Dict

@dataclass
class Message:
    role: Literal["system", "user", "assistant", "tool"]
    content: str
    tool_calls: Optional[List[ToolCall]] = None
    tool_call_id: Optional[str] = None
    

