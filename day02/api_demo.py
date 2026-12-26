import requests

url = "https://api.github.com/users/zsq320"
resp = requests.get(url,timeout=10)

print("状态码:",resp.status_code)
data = resp.json()
print("用户名:",data["login"])
print("公开仓库数:",data["public_repos"])