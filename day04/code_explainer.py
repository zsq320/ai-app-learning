import os
import requests
from dotenv import load_dotenv

#读取 .env里的密钥
load_dotenv()
api_key = os.getenv("ZHIPU_API_KEY")
url = "https://open.bigmodel.cn/api/paas/v4/chat/completions" 
headers = {
    "Authorization": f"Bearer {api_key}",
    "content-Type": "application/json",
}

def ask_llm(question):
    payload = {
        "model":"glm-4-flash",
        "messages":[
            {"role":"system","content":"你是一个编程老师，用通俗语言解释代码，不超过150字"},
            {"role":"user","content":question},
        ],
    }
    try:
        resp = requests.post(url,headers=headers,json=payload,timeout=30)
        if resp.status_code == 200:
            return resp.json()["choices"][0]["message"]["content"]
        else:
            return f"调用失败，状态码{resp.status_code}"
    except requests.exceptions.RequestException as e:
        return f"网络出错：{e}"

while True:
    code = input("粘贴要解释的代码（输入退出结束)：")
    if code == "退出":
        break
    answer = ask_llm(f"请解释这段代码:\n{code}")
    print("解释:",answer)
    