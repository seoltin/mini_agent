# Mini Agent 🤖

一个超级简单的 AI 助手项目，就像一个会聊天的机器人，还能帮你算数学题、查订单、读文件！

## 📖 这是什么

想象一下：你有一个智能小伙伴，你可以跟它聊天，还可以让它帮你做事情。比如你说"帮我算一下 2+3"，它就会调用计算器工具帮你算出结果。

这个项目就是用 Python 写的这样一个智能助手，它背后用了阿里云的通义千问大模型。

## 🚀 怎么运行

### 第一步：安装依赖

首先你需要安装项目需要的 Python 库。打开终端，进入这个项目的文件夹，然后运行：

```bash
pip install openai pydantic requests
```

如果你的电脑上没有 `pip`，可以试试：

```bash
python3 -m pip install openai pydantic requests
```

### 第二步：运行程序

在终端里输入：

```bash
python3 run.py
```

然后你就会看到：

```
Mini Agent 已启动， 输入'Exit'退出
可用工具：calculator, query_order, read_file

你：
```

现在就可以跟它聊天啦！

## 💬 使用示例

### 1. 简单聊天

```
你：你好
Agent:你好！有什么可以帮助你的吗？
```

### 2. 计算器功能

```
你：帮我算一下 2+3
Agent:2+3 等于 5。
```

### 3. 查询订单

```
你：帮我查一下订单 ORD001
Agent:{"order_id": "ORD001", "customer": "张三", "amount": 99.9}
```

### 4. 读取文件

```
你：帮我读一下 README.md
Agent:# Mini Agent 🤖
...
```

### 5. 退出

```
你：exit
再见！
```

## 📂 项目结构

项目里的文件都有各自的作用，就像一个团队里每个人都有分工：

```
mini_agent/
├── run.py              # 启动文件，程序从这里开始运行
├── src/
│   └── mini_agent/     # 核心代码文件夹
│       ├── agent.py    # Agent 的大脑，负责思考和决策
│       ├── model.py    # 连接 AI 模型的桥梁
│       ├── tools.py    # 工具集合（计算器、查订单、读文件）
│       ├── message.py  # 消息格式定义
│       ├── config.py   # 配置信息（API 地址、密钥等）
│       └── logger.py   # 日志记录器
└── pyproject.toml      # 项目依赖配置
```

### 各个文件的作用

| 文件 | 作用 | 简单比喻 |
|------|------|----------|
| `agent.py` | AI 助手的核心逻辑，决定什么时候调用工具 | 大脑 |
| `model.py` | 负责跟阿里云的 AI 模型对话 | 嘴巴和耳朵 |
| `tools.py` | 包含计算器、查订单、读文件三个工具 | 工具箱 |
| `message.py` | 定义消息的格式 | 语言规则 |
| `config.py` | 存放 API 密钥等配置信息 | 身份证 |
| `logger.py` | 记录程序运行时的日志 | 日记本 |

## 🛠️ 可用工具

目前这个助手有三个工具：

1. **calculator（计算器）**：帮你算数学题，比如 `2+3`、`math.sqrt(16)`
2. **query_order（查询订单）**：查询订单信息，目前支持 `ORD001` 和 `ORD002`
3. **read_file（读取文件）**：读取指定路径的文件内容

## 🔧 配置说明

### 设置 API 密钥

项目使用环境变量来管理 API 密钥，这样更安全：

```bash
export MINI_AGENT_API_KEY=你的阿里云API密钥
python3 run.py
```

如果你不想每次都输入，可以把这行加到你的配置文件里：

```bash
echo 'export MINI_AGENT_API_KEY=你的阿里云API密钥' >> ~/.zshrc
```

### 修改其他配置

如果你需要修改模型地址、模型名称等，可以编辑 `run.py` 文件：

```python
config = AgentConfig(
    model_base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model_api_key=model_api_key,  # 从环境变量读取
    model_name="qwen-turbo",
    max_steps=10,
    timeout=300,
    retry_count=3,
)
```

- `model_base_url`: AI 模型的服务地址（不用改）
- `model_name`: 模型名称（不用改）
- `max_steps`: 最大思考步数（默认10步）
- `timeout`: 超时时间（默认300秒）
- `retry_count`: 失败重试次数（默认3次）

## 🧠 工作原理

这个助手是怎么工作的呢？就像这样：

1. 你输入一个问题
2. 助手把问题发给 AI 模型
3. AI 模型决定：
   - 如果不需要工具，直接回答你
   - 如果需要工具，告诉助手调用哪个工具
4. 助手调用工具，拿到结果
5. 助手把工具结果再发给 AI 模型
6. AI 模型根据工具结果给你最终答案

## 📝 注意事项

1. 需要有阿里云的 API 密钥才能使用
2. 程序会记录运行日志，方便调试
3. 如果遇到错误，会自动重试最多3次
4. 输入 `exit` 或 `Exit` 可以退出程序

## 🛡️ 安全提醒

- API 密钥不要泄露给别人
- 读取文件时要注意文件路径的安全性
- 计算器使用了 `eval` 函数，只支持数学表达式，不要输入其他代码

---

祝你使用愉快！🎉
