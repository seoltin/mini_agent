
import re
import time
from typing import List

from mini_agent.logger import AgentLogger
from mini_agent.model import ModelClient
from mini_agent.tools import TOOL_DESCRIPTIONS, TOOLS
from mini_agent.message import Message


class MiniAgent:
    def __init__(self, model_client: ModelClient, logger: AgentLogger):
        self.model_client = model_client
        self.logger = logger
        self.messages: List[Message] = []
        self.max_steps = 10
        self.timeout = 300
        self.retry_count = 3

    def add_system_prompt(self):
        tool_desc = "\n".join([
            f"-{name}: {desc['description']}"
            for name, desc in TOOL_DESCRIPTIONS.items()

        ])
        system_prompt = f"""你是一个助手，可以调用工具。
        可用工具：{tool_desc}

        如果需要调用工具，请按以下格式输出：
        <tool_call>
        <function name ="工具名">
        <parameters name ="参数名">值</parameters>
        </function>
        </tool_call>

        不需要调用工具时，直接回答。"""
        self.messages.append(Message(role="system", content=system_prompt))

    def _parse_tool_calls(self, content: str) -> List[dict]:
        tool_calls = []
        pattern = r'<tool_call>(.*?)(?:</tool_call>|$)'
        matches = re.findall(pattern, content, re.DOTALL)
        for idx, match in enumerate(matches):
            func_match = re.search(r'<function name\s*=\s*"([^"]+)">', match)
            if not func_match:
                continue
            tool_name = func_match.group(1)
            param_matches = re.findall(
                r'<parameters name\s*=\s*"([^"]+)">([^<]+)</parameters>',
                match
            )
            arguments = {name: value.strip() for name, value in param_matches}
            tool_calls.append({
                "id": f"call_{idx}",
                "name": tool_name,
                "arguments": arguments
            })
        return tool_calls

    def run(self, user_input: str) -> str:
        self.messages = []
        self.add_system_prompt()
        self.messages.append(Message(role="user", content=user_input))

        start_time = time.time()
        step = 0

        while step < self.max_steps:
            if time.time() - start_time > self.timeout:
                self.logger.log("超时", level="error")
                return "超时，请简化问题"
            
            step += 1
            self.logger.log(f"步骤{step}/{self.max_steps}")

            try:
                model_response = self.model_client.call(self.messages)
                self.logger.log_token_usage(model_response.get("usage"))

                content = model_response.get("content", "") or ""
                tool_calls = model_response.get("tool_calls", []) or []

                if not tool_calls:
                    tool_calls = self._parse_tool_calls(content)

                if not tool_calls:
                    self.logger.log("直接回答", content=content)
                    return content
                
                self.messages.append(Message(role="assistant", content=content))

                for tc in tool_calls:
                    tool_name = tc["name"]
                    arguments = tc["arguments"]
                    call_id = tc["id"]

                    if tool_name not in TOOLS:
                        self.logger.log(f"未知工具：{tool_name}不存在", level="error")
                        tool_result = f"未知工具：{tool_name}"
                    else:
                        self.logger.log(f"调用工具：{tool_name}", arguments=arguments)
                        tool_result = TOOLS[tool_name](arguments)
                    
                    self.messages.append(Message(
                        role="tool",
                        content=tool_result,
                        tool_call_id=call_id
                    ))

            except Exception as e:
                self.logger.log(f"调用模型失败：{e}", level="error")
                if step < self.retry_count:
                    self.logger.log(f"重试{step}/{self.retry_count}")
                    continue
                return f"调用模型失败，{e}"

        self.logger.log("达到最大步数", level="error")
        return "达到最大步数，简化问题"   
        

