from typing import Dict
import math

def calculator(args: Dict) -> str:
    expression = args.get("expression", "")
    try:
        result = eval(expression, {"math": math}, {})
        return str(result)
    except Exception as e:
        return f"计算错误：{e}"
    
def query_order(args: Dict) -> str:
    order_id = args.get("order_id", "")
    orders = {
        "ORD001": {"order_id": "ORD001", "customer": "张三", "amount": 99.9},
        "ORD002": {"order_id": "ORD002", "customer": "李四", "amount": 199.9},
    }

    return str(orders.get(order_id, {"error": "订单不存在"}))

def read_file(args: Dict) -> str:
    file_path = args.get("file_path", "")

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
            return content
    except Exception as e:
        return f"读取文件失败{e}"
    
TOOLS = {
    "calculator": calculator,
    "query_order": query_order,
    "read_file": read_file
}

TOOL_DESCRIPTIONS = {
    "calculator": {"description": "计算器，参数：expression(表达式)"},
    "query_order": {"description": "查询订单，参数：order_id（订单号）"},
    "read_file": {"description": "读取文件，参数：file_path（文件路径）"}
}
