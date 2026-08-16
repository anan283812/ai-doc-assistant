# AI 智能文档助手

基于 Python 调用 DeepSeek 大模型 API，实现智能文档分析的工具。支持文档摘要、关键词提取、文档问答、中英翻译等功能。

## 功能介绍

| 功能 | 说明 |
|------|------|
| 文档摘要 | 自动生成文档核心内容摘要（200字以内） |
| 关键词提取 | 从文档中提取 5-8 个关键词 |
| 文档问答 | 根据文档内容回答用户提问 |
| 中英翻译 | 将文档内容翻译成英文 |

## 技术栈

- Python 3.x
- DeepSeek API（大语言模型）
- openai 库（API 调用）
- Prompt Engineering（通过设计不同 System Prompt 实现多功能复用）

## 核心原理

项目核心是 **Prompt Engineering**：同一个大模型 API，通过传入不同的 System Prompt（系统指令），实现不同的功能。

```
用户选择功能 → 读取文档 → 拼接对应的 System Prompt → 调用 API → 返回结果
```

例如：
- 摘要功能的 Prompt：`"你是一个文档总结助手。请用简洁的语言总结以下文档的核心内容，不超过 200 字。"`
- 翻译功能的 Prompt：`"你是一个翻译助手。请将以下文档翻译成英文。"`

## 快速开始

### 1. 安装依赖

```bash
pip install openai
```

### 2. 配置 API Key

在代码中填入你的 DeepSeek API Key：

```python
client = OpenAI(
    api_key="你的API Key",
    base_url="https://api.deepseek.com"
)
```

API Key 获取地址：https://platform.deepseek.com/

### 3. 准备文档

在项目目录下新建一个 `test.txt` 文件，写入任意文本内容。

### 4. 运行

```bash
python ai_doc_assistant.py
```

按提示输入文件路径，选择功能即可。

## 项目结构

```
ai-doc-assistant/
├── ai_doc_assistant.py   # 主程序
├── test.txt              # 测试文档（自行创建）
└── README.md             # 项目说明
```

## 扩展功能

只需在代码中添加新的函数和对应的 System Prompt，即可扩展新功能：

```python
def new_feature(text):
    system_prompt = "你是一个XX助手。请对以下文档执行XX操作。"
    return ai_chat(system_prompt, text)
```
