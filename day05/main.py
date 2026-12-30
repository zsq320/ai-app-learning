import os
import requests
from dotenv import load_dotenv
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

load_dotenv("../.env")
api_key = os.getenv("ZHIPU_API_KEY")
url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
headers = {"Authorization": f"Bearer {api_key}"}


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    tool: str
    text: str


tools = {
    "explain": "你是编程老师。任务：解释用户给的代码。输出格式：先一句话说它干什么，再逐行解释，最后举一个例子。约束：不超过200字，用通俗语言。",
    "translate": "你是翻译。任务：把用户输入翻译成中文。输出格式：只输出译文。约束：不加解释、不加引号。",
    "summary": "你是总结助手。任务：总结用户给的文本，输出格式：先给出一句话总结，再列3个要点。约束:要点用短句。",
}
@app.get("/")
def read_root():
    return {"message": "Hello FastAPI"}
@app.post("/chat") #装饰器：把函数绑定到POST/chat
def chat(req: ChatRequest):
    if req.tool not in tools:
        raise HTTPException(status_code=400,detail="tool必须是explain/translate/summary之一")
    if not req.text.strip():
        raise HTTPException(status_code=400,detail="text不能为空")
    system_prompt = tools[req.tool]
    payload = {
        "model": "glm-4-flash",
        "messages":[
            {"role": "system", "content": system_prompt},
            {"role": "user","content": req.text},
        ],
    }
    resp = requests.post(url,headers=headers,json=payload,timeout=30)
    data = resp.json()
    print(resp.status_code,data)
    answer = data["choices"][0]["message"]["content"]
    return {"answer": answer}