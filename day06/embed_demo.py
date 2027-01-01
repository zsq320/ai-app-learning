from sentence_transformers import SentenceTransformer   #导入向量化工具
import numpy as np  # 导入数值计算库，算相似度用

model = SentenceTransformer("day06/bge-model")   # 加载本地模型，不用联网

sentences = ["变量用来保存数据","变量是存值的","今天天气不错"]  # 三句话：前两句意思相近，第三句不相干
vectors = model.encode(sentences)   # 把三句话变成三个向量
print("向量形状:",vectors.shape)    # 打印形状，应该是(3,512)

def cosine(a,b): # 定义余弦相似度函数，a,b是两个向量
    return np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))  #点积除以模长乘积

print("句子1和句子2的相似度:",cosine(vectors[0],vectors[1]))  # 前两句相似度高
print("句子1和句子3的相似度:",cosine(vectors[0],vectors[2]))  # 第三句相似度低