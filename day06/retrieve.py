from chunker import split_by_heading  # 从同文件夹的chunker.py导入按标题切段的函数


with open("day06/test_doc.md", encoding="utf-8") as f: # 打开测试文档，路径是相对于 D:\ai-app-learning 的
    text = f.read()


chunks = split_by_heading(text)
print("共",len(chunks), "段")
for c in chunks:
    print(c["heading"])

import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("day06/bge-model")
chunk_texts = [c["text"] for c in chunks]
chunk_vecs = model.encode(chunk_texts)
print("段向量形状:", chunk_vecs.shape)

def cosine(a,b):
    return np.dot(a,b) / (np.linalg.norm(a) * np.linalg.norm(b))

question = "今天天气怎么样？"
q_vec = model.encode([question])[0]
scores = [cosine(q_vec, v) for v in chunk_vecs]
for c,s in sorted(zip(chunks,scores), key=lambda x:x[1],reverse=True):
    print(round(float(s),3),c["heading"])

ranked = sorted(zip(chunks,scores),key=lambda x: x[1],reverse=True)
top_score = ranked[0][1]
print("top-1分数:",round(float(top_score),3))
if top_score < 0.4:
    print("拒答：文档中没有相关内容")   #直接拒答，不调模型，省钱省时间
else:
    context = ""
    for c,s in ranked[:2]:
        context += f"【{c['heading']}】\n{c['text']}\n\n"
    print(context)
    import os
    import requests
    from dotenv import load_dotenv
    load_dotenv()
    api_key = os.getenv("ZHIPU_API_KEY")
    system_prompt = "你是问答助手。只根据给出的材料回答，材料里面没有就说不知道，回答末尾标注引用来源的标题。材料冲突时以最新为准。"
    user_prompt = f"材料: \n{context}\n问题: {question}"
    resp = requests.post(
        "https://open.bigmodel.cn/api/paas/v4/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={"model": "glm-4-flash", "messages": [{"role": "system", "content": system_prompt},{"role":"user","content": user_prompt}]},
        timeout=30,
    )
    print(resp.status_code)
    answer = resp.json()["choices"][0]["message"]["content"]
    print(answer)