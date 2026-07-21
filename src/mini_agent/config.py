
from dataclasses import dataclass


@dataclass
class AgentConfig:
    model_base_url: str = ""
    model_api_key: str = ""
    model_name: str = ""
    max_steps: int = 10
    timeout: int = 300
    retry_count: int = 3
