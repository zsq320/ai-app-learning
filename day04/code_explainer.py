import os
import requests
import json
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
    try:
        resp = requests.post(url,headers=headers,json=payload,timeout=30,stream=True)
        if resp.status_code != 200:
            return f"调用失败，状态码 {resp.status_code}"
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
    except requests.exceptions.RequestException as e:
        return f"网络出错：{e}"


#三个功能的人设字典，编号->(功能名，人设)
tools = {
    "1":("解释代码","你是一个编程老师，用通俗语言解释代码，不超过150字"),
    "2":("翻译英文","你是一个翻译，只能输出译文，不要解释"),
    "3":("总结文本","你是一个总结助手，用一句话总结用户给的文本"),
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
