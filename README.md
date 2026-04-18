# PyLog Beautifier 浏览器插件

一个简单的Chrome/Edge浏览器插件，用于将Python对象的repr输出格式化为易读的缩进格式。

## 功能

将剪贴板中Python对象的单行repr输出格式化为带有适当缩进和换行的易读格式。

### 输入示例
```python
ModelRequest(model=ChatDeepSeek(output_version=None, profile={}, client=<openai.resources.chat.completions.completions.Completions object at 0x105f6da90>), messages=[HumanMessage(content='查询订单ORD123456的状态？', additional_kwargs={}, id='3c8e7016')])
```

### 输出示例
```python
ModelRequest(
    model = ChatDeepSeek(
        output_version = None,
        profile = {},
        client = <openai.resources.chat.completions.completions.Completions object at 0x105f6da90>
    ),
    messages = [
        HumanMessage(
            content = '查询订单ORD123456的状态？',
            additional_kwargs = {},
            id = '3c8e7016'
        )
    ]
)
```

## 安装方法

### Chrome 浏览器

1. 打开 Chrome 浏览器，在地址栏输入 `chrome://extensions/`
2. 开启右上角的「开发者模式」
3. 点击「加载已解压的扩展程序」
4. 选择本插件所在的文件夹（`PyLogBeautifier`）
5. 插件安装完成，工具栏会出现插件图标

### Edge 浏览器

1. 打开 Edge 浏览器，在地址栏输入 `edge://extensions/`
2. 开启左侧的「开发人员模式」
3. 点击「加载解压缩的扩展」
4. 选择本插件所在的文件夹（`PyLogBeautifier`）
5. 插件安装完成

## 使用方法

1. 复制Python对象的repr输出到剪贴板（Ctrl+C / Cmd+C）
   - 例如：`print(your_object)` 或日志中的对象输出
2. 点击浏览器工具栏中的插件图标
3. 点击「📋 读取剪贴板并格式化」按钮
4. 格式化结果会自动复制到剪贴板
5. 直接粘贴（Ctrl+V / Cmd+V）到文档、聊天或代码编辑器中即可

## 支持的功能

- 自动识别和处理 Python 对象的括号结构：`()`, `[]`, `{}`
- 正确处理字符串中的引号
- 空容器优化：`{}`, `[]`, `()` 保持单行
- 等号格式化：`=` 两边自动添加空格
- 清理多余空行
- 保留字符串内容不变

## 适用场景

- 查看Python日志中的复杂对象输出
- 分析LangChain、Pydantic等框架的对象状态
- 将单行JSON或字典格式化为易读格式
- 代码调试时的对象打印结果美化

## 文件结构

```
PyLogBeautifier/
├── manifest.json     # 插件配置文件
├── popup.html        # 插件弹窗界面
├── popup.js          # Python repr格式化核心逻辑
├── icons/            # 图标文件夹
│   ├── icon16.png    # 16x16 图标
│   ├── icon48.png    # 48x48 图标
│   └── icon128.png   # 128x128 图标
└── README.md         # 使用说明
```

## 许可证

MIT License
