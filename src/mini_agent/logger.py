import logging
from typing import Dict, Optional


class AgentLogger:
    def __init__(self):
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s"
        )
        self.logger = logging.getLogger("mini_agent")
        self.total_tokens = 0


    def log(self, message:str, level: str = "info", **kwargs):
        if level == "error":
            self.logger.error(f"{message} {kwargs}")
        else:
            self.logger.info(f"{message} {kwargs}")

    def log_token_usage(self, usage: Optional[Dict]):
        if usage:
            self.total_tokens += usage.get("total_tokens", 0)
            self.log(f"Token 使用：{usage}", level="debug")
