import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("ZHIPU_API_KEY")
url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",
}
payload = {
    "model": "glm-4-flash",
    "messages":[
        {"role":"user","content":"写一首四句的诗，主题是秋天"},

    ],
    "stream": True,
}


resp = requests.post(url,headers=headers,json=payload,timeout=30,stream=True)
print("状态码:",resp.status_code)
for line in resp.iter_lines():
    if not line:
        continue
    text = line.decode("utf-8")
    if text == "data: [DONE]":
        break
    data = json.loads(text[6:])
    delta = data["choices"][0]["delta"]
    piece = delta.get("content","")
    print(piece,end="",flush=True)
print()