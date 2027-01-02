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

question = "变量是用来干什么的？"
q_vec = model.encode([question])[0]
scores = [cosine(q_vec, v) for v in chunk_vecs]
for c,s in sorted(zip(chunks,scores), key=lambda x:x[1],reverse=True):
    print(round(float(s),3),c["heading"])