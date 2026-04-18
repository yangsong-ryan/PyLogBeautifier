import re


def format_python_repr(text):
    # 1. 预处理：压缩多余空格
    text = re.sub(r'\s+', ' ', text.strip())

    formatted = ""
    indent_level = 0
    indent_str = "    "
    i = 0
    in_quotes = None

    while i < len(text):
        char = text[i]

        # 处理引号逻辑
        if char in ("'", '"') and (i == 0 or text[i - 1] != '\\'):
            if in_quotes == char:
                in_quotes = None
            elif not in_quotes:
                in_quotes = char

        if in_quotes:
            formatted += char
        else:
            # --- 新增：空容器处理逻辑 ---
            # 检查是否是 {}, [], () 这种空结构
            if i + 1 < len(text):
                pair = text[i:i + 2]
                if pair in ('{}', '[]', '()'):
                    formatted += pair
                    i += 2  # 跳过这两个字符
                    continue
            # ---------------------------

            if char in ('(', '[', '{'):
                indent_level += 1
                formatted += char + "\n" + (indent_str * indent_level)
            elif char in (')', ']', '}'):
                indent_level -= 1
                formatted = formatted.rstrip() + "\n" + (indent_str * indent_level) + char
            elif char == ',':
                formatted += char + "\n" + (indent_str * indent_level)
                if i + 1 < len(text) and text[i + 1] == ' ':
                    i += 1
            elif char == '=':
                formatted += " = "
            else:
                formatted += char
        i += 1

    return re.sub(r'\n\s*\n', '\n', formatted)


# 测试带有空容器的数据
test_data = """
ModelRequest(model=ChatDeepSeek(output_version=None, profile={}, client=<openai.resources.chat.completions.completions.Completions object at 0x105f6da90>, async_client=<openai.resources.chat.completions.completions.AsyncCompletions object at 0x105f6e660>, root_client=<openai.OpenAI object at 0x105588590>, root_async_client=<openai.AsyncOpenAI object at 0x105f6dbe0>, model_name='deepseek-chat', model_kwargs={}, openai_api_key=SecretStr('**********'), openai_api_base='https://api.deepseek.com', openai_proxy=None, api_key=SecretStr('**********'), api_base='https://api.deepseek.com/v1'), messages=[HumanMessage(content='查询订单ORD123456的状态？', additional_kwargs={}, response_metadata={}, id='3c8e7016-a014-4d4a-937e-1d7ea9a3f5f2'), AIMessage(content='我来帮您查询订单ORD123456的状态信息。', additional_kwargs={'refusal': None}, response_metadata={'token_usage': {'completion_tokens': 57, 'prompt_tokens': 429, 'total_tokens': 486, 'completion_tokens_details': None, 'prompt_tokens_details': {'audio_tokens': None, 'cached_tokens': 384}, 'prompt_cache_hit_tokens': 384, 'prompt_cache_miss_tokens': 45}, 'model_provider': 'deepseek', 'model_name': 'deepseek-chat', 'system_fingerprint': 'fp_eaab8d114b_prod0820_fp8_kvcache_new_kvcache_20260410', 'id': 'd52b165b-10dd-49a3-a732-e7d4e0feae58', 'finish_reason': 'tool_calls', 'logprobs': None}, id='lc_run--019da028-53aa-7112-9766-042da85b73de-0', tool_calls=[{'name': 'query_order_info', 'args': {'order_id': 'ORD123456'}, 'id': 'call_00_vt78GtC22qBKTJ5f9RZEZAXM', 'type': 'tool_call'}], invalid_tool_calls=[], usage_metadata={'input_tokens': 429, 'output_tokens': 57, 'total_tokens': 486, 'input_token_details': {'cache_read': 384}, 'output_token_details': {}}), ToolMessage(content='{"status": "已发货", "items": ["手机X1"], "create_time": "2025-01-15"}', name='query_order_info', id='98e4613e-e350-476b-8085-43bc8e68a3ec', tool_call_id='call_00_vt78GtC22qBKTJ5f9RZEZAXM')], system_message=None, tool_choice=None, tools=[StructuredTool(name='query_order_info', description='根据订单ID查询订单的详细信息，包括状态、商品列表和创建时间。', args_schema=<class 'langchain_core.utils.pydantic.query_order_info'>, func=<function query_order_info at 0x10165b100>), StructuredTool(name='search_faq', description='根据关键词从知识库中检索相关的政策条款或解决方案。', args_schema=<class 'langchain_core.utils.pydantic.search_faq'>, func=<function search_faq at 0x103042480>)], response_format=None, state={'messages': [HumanMessage(content='查询订单ORD123456的状态？', additional_kwargs={}, response_metadata={}, id='3c8e7016-a014-4d4a-937e-1d7ea9a3f5f2'), AIMessage(content='我来帮您查询订单ORD123456的状态信息。', additional_kwargs={'refusal': None}, response_metadata={'token_usage': {'completion_tokens': 57, 'prompt_tokens': 429, 'total_tokens': 486, 'completion_tokens_details': None, 'prompt_tokens_details': {'audio_tokens': None, 'cached_tokens': 384}, 'prompt_cache_hit_tokens': 384, 'prompt_cache_miss_tokens': 45}, 'model_provider': 'deepseek', 'model_name': 'deepseek-chat', 'system_fingerprint': 'fp_eaab8d114b_prod0820_fp8_kvcache_new_kvcache_20260410', 'id': 'd52b165b-10dd-49a3-a732-e7d4e0feae58', 'finish_reason': 'tool_calls', 'logprobs': None}, id='lc_run--019da028-53aa-7112-9766-042da85b73de-0', tool_calls=[{'name': 'query_order_info', 'args': {'order_id': 'ORD123456'}, 'id': 'call_00_vt78GtC22qBKTJ5f9RZEZAXM', 'type': 'tool_call'}], invalid_tool_calls=[], usage_metadata={'input_tokens': 429, 'output_tokens': 57, 'total_tokens': 486, 'input_token_details': {'cache_read': 384}, 'output_token_details': {}}), ToolMessage(content='{"status": "已发货", "items": ["手机X1"], "create_time": "2025-01-15"}', name='query_order_info', id='98e4613e-e350-476b-8085-43bc8e68a3ec', tool_call_id='call_00_vt78GtC22qBKTJ5f9RZEZAXM')]}, runtime=Runtime(context={'query_type': 'xxx', 'uid': 'user123'}, store=None, stream_writer=<function Pregel.stream.<locals>.stream_writer at 0x10559f7e0>, previous=None, execution_info=ExecutionInfo(checkpoint_id='1f13b123-c2d8-62a6-8002-51e9693f142d', checkpoint_ns='model:c6cd547a-ff94-38b3-d281-9f6d0fe3c07c', task_id='c6cd547a-ff94-38b3-d281-9f6d0fe3c07c', thread_id=None, run_id=None, node_attempt=1, node_first_attempt_time=1776508493.0263581), server_info=None), model_settings={})
"""
print(format_python_repr(test_data))