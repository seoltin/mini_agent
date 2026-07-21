
from typing import Dict, List

from openai import OpenAI
from .message import Message


class ModelClient:
    def __init__(self, base_url: str, api_key: str, model: str):
        self.client = OpenAI(base_url=base_url, api_key=api_key)
        self.model = model

    def call(self, messages: List[Message]) -> Dict:
        formatted = []
        for msg in messages:
            item = {"role": msg.role, "content": msg.content}
            if msg.tool_calls:
                item["tool_calls"] = [
                    {"id": tc.id, "name": tc.name, "arguments": tc.arguments}
                    for tc in msg.tool_calls
                ]
            formatted.append(item)
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=formatted,
        )

        usage_dict = {
            "prompt_tokens": response.usage.prompt_tokens,
            "completion_tokens": response.usage.completion_tokens,
            "total_tokens": response.usage.total_tokens
        } if response.usage else None

        tool_calls_list = []
        if response.choices[0].message.tool_calls:
            for tc in response.choices[0].message.tool_calls:
                tool_calls_list.append({
                    "id": tc.id,
                    "name": tc.function.name,
                    "arguments": tc.function.arguments
                })

        return {
            "content": response.choices[0].message.content,
            "tool_calls": tool_calls_list,
            "usage": usage_dict
        }

        