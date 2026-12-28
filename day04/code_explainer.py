import os
import requests
import json
import time
from dotenv import load_dotenv

#读取 .env里的密钥
load_dotenv()
api_key = os.getenv("ZHIPU_API_KEY")
url = "https://open.bigmodel.cn/api/paas/v4/chat/completions" 
headers = {
    "Authorization": f"Bearer {api_key}",
    "content-Type": "application/json",
}

def ask_llm(system_prompt,question):
    payload = {
        "model":"glm-4-flash",
        "messages":[
            {"role":"system","content":system_prompt},
            {"role":"user","content":question},
        ],
        "stream":True,
    }
    for attempt in range(3):
        try:
            resp = requests.post(url,headers=headers,json=payload,timeout=30,stream=True)
            if resp.status_code == 200:
                full_text =""
                for line in resp.iter_lines():
                    if not line:
                        continue
                    text = line.decode("utf-8")
                    if text == "data: [DONE]":
                        break
                    data = json.loads(text[6:])
                    piece = data["choices"][0]["delta"].get("content","")
                    print(piece,end="",flush=True)
                    full_text += piece
                print()
                return full_text
            elif resp.status_code in (429,500,502,503):
                print(f"第{attempt+1}次失败(状态码{resp.status_code}),准备重试...")
            else:
                return f"调用失败，状态码{resp.status_code}"
        except requests.exceptions.RequestException as e:
            print(f"第{attempt+1}次网络错误，准备重试...")
        time.sleep(2 ** attempt)
    return "重试3次仍失败，请检查网络"


#三个功能的人设字典，编号->(功能名，人设)
tools = {  # 功能字典：编号 -> (功能名, 人设)
    "1": ("解释代码", "你是编程老师。任务：解释用户给的代码。输出格式：先一句话说它干什么，再逐行解释，最后举一个例子。约束：不超过200字，用通俗语言。"),
    "2": ("翻译英文", "你是翻译。任务：把用户输入翻译成中文。输出格式：只输出译文。约束：不加解释、不加引号。"),
    "3": ("总结文本", "你是总结助手。任务：总结用户给的文本。输出格式：先给一句话总结，再列3个要点。约束：要点用短句。"),
}

while True:
    print("\n===AI小工具===")
    for key,(name,_) in tools.items():
        print(f"{key}.{name}")
    print("0.退出")
    choice = input("请选择功能：")
    if choice == "0":
        break
    if choice not in tools:
        print("没有这个功能")
        continue
    name,system_prompt = tools[choice]
    text = input(f"请输入要{name}的内容：")
    answer = ask_llm(system_prompt,text)
    

    with open("history.txt","a",encoding="utf-8")as f:
        f.write(f"[{name}]输入：{text}\n")
        f.write(f"结果：{answer}\n\n")
    print("已保存到history.txt")
    1
