from dataclasses import dataclass
from typing import Dict, Any, Optional

@dataclass
class ToolCall:
    tool: str
    args: Dict[str, Any]
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> Optional['ToolCall']:
        try:
            return cls(tool=data['tool'], args=data['args'])
        except (KeyError, TypeError):
            return None

@dataclass
class LLMResponse:
    content: str
    tool_calls: list[ToolCall]
    
    @property
    def is_tool_call(self) -> bool:
        return len(self.tool_calls) > 0