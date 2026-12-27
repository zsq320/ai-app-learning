import requests

url = "https://api.github.com/users/zsq320"
try:
    resp = requests.get(url,timeout=10,headers={"User-Agent":"ai-app-learning"})
    if resp.status_code == 200:
        data =resp.json()
        print("用户名：",data["login"])
    else:
        print("请求失败，状态码:",resp.status_code)
except requests.exceptions.RequestException as e:
    print("网络出错了:",e)