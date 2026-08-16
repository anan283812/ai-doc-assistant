from openai import OpenAI
import os

# 清除系统里可能存在的坏代理设置（HTTPS_PROXY 指向无效端口会导致连接失败）
for _k in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy", "ALL_PROXY", "all_proxy"):
    os.environ.pop(_k, None)

# ========== 第一步：配置 API ==========
client = OpenAI(
    api_key="sk-43374d0007fd4d3f8031ae463795dc7d",  # 换成你自己的 API Key
    base_url="https://api.deepseek.com"        # DeepSeek 的 API 地址
)


def read_file(file_path):
    """读取文本文件内容"""
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def ai_chat(system_prompt, user_content):
    """调用 DeepSeek API 进行对话"""
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content}
        ]
    )
    return response.choices[0].message.content


def summarize(text):
    """生成文档摘要"""
    system_prompt = "你是一个文档总结助手。请用简洁的语言总结以下文档的核心内容，不超过 200 字。"
    return ai_chat(system_prompt, text)


def extract_keywords(text):
    """提取关键词"""
    system_prompt = "你是一个文本分析助手。请从以下文档中提取 5-8 个关键词，用逗号分隔，不要编号。"
    return ai_chat(system_prompt, text)


def answer_question(text, question):
    """根据文档内容回答问题"""
    system_prompt = "你是一个文档问答助手。请根据以下文档内容回答用户的问题。如果文档中没有相关信息，请回答'文档中未提及此内容'。"
    user_content = f"文档内容：\n{text}\n\n问题：{question}"
    return ai_chat(system_prompt, user_content)
def translate(text):
    system_prompt = "你是一个翻译助手，请将以下文档翻译成英文"
    return ai_chat(system_prompt, text)

# ========== 主程序 ==========
def main():
    print("=" * 50)
    print("    AI 智能文档助手")
    print("=" * 50)
    print()

    # 读取文件
    file_path = input("请输入文档路径（如 test.txt）：")
    if not os.path.exists(file_path):
        print("文件不存在，请检查路径！")
        return

    text = read_file(file_path)
    print(f"\n已读取文档，共 {len(text)} 个字符\n")

    while True:
        print("-" * 50)
        print("请选择功能：")
        print("1. 生成摘要")
        print("2. 提取关键词")
        print("3. 问答（根据文档回答问题）")
        print("4. 退出")
        print("5.翻译成英文")
        print("-" * 50)

        choice = input("请输入选项（1-5）：")

        if choice == "1":
            print("\n正在生成摘要...\n")
            result = summarize(text)
            print("【摘要】")
            print(result)
            print()

        elif choice == "2":
            print("\n正在提取关键词...\n")
            result = extract_keywords(text)
            print("【关键词】")
            print(result)
            print()

        elif choice == "3":
            question = input("\n请输入你的问题：")
            print("\n正在思考...\n")
            result = answer_question(text, question)
            print("【回答】")
            print(result)
            print()

        elif choice == "4":
            print("\n感谢使用，再见！")
            break
        elif choice == "5":
            english = translate(text)
            print(english)

        else:
            print("\n无效选项，请重新输入！\n")


if __name__ == "__main__":
    main()