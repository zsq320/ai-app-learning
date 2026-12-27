import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("ZHIPU_API_KEY")

url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",
}

messages = [
    {"role":"system","content":"你是一个毒舌但热心的编程老师,回答不超过80字"},
]


while True:
    user_input = input("你：")
    if user_input =="退出":
        break
    messages.append({"role":"user","content":user_input})
    payload = {"model":"glm-4-flash","messages":messages}
    try:
        resp = requests.post(url,headers=headers,json=payload,timeout=30)
        if resp.status_code == 200:
            reply = resp.json()["choices"][0]["message"]["content"]
            print("老师：",reply)
            messages.append({"role":"assistant","content":reply})
        else:
            print("调用失败:",resp.text)
    except requests.exceptions.RequestException as e:
        print("网络出错：",e)