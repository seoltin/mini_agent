
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from mini_agent.agent import MiniAgent
from mini_agent.config import AgentConfig
from mini_agent.model import ModelClient
from mini_agent.logger import AgentLogger


def main():
    model_api_key = os.getenv("MINI_AGENT_API_KEY")
    if not model_api_key:
        print("错误：请设置环境变量 MINI_AGENT_API_KEY")
        print("使用方法：export MINI_AGENT_API_KEY=你的API密钥")
        sys.exit(1)

    config = AgentConfig(
        model_base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
        model_api_key=model_api_key,
        model_name="qwen-turbo",
        max_steps=10,
        timeout=300,
        retry_count=3,
    )

    model_client = ModelClient(
        base_url=config.model_base_url,
        api_key=config.model_api_key,
        model=config.model_name
    )

    logger = AgentLogger()
    agent = MiniAgent(model_client, logger)

    print("Mini Agent 已启动， 输入'Exit'退出")
    print("可用工具：calculator, query_order, read_file")
    print()

    while True:
        try:

            user_input = input("你：")
        except EOFError:
            print("\n再见！")
            break

        if user_input.lower() == "exit":
            print("再见！")
            break

        print("思考中")
        result = agent.run(user_input)
        print(f"Agent:{result}")
        print()

if __name__ == "__main__":
    main()

        
    