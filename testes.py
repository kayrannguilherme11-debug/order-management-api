import requests
headers = {
    "Authorization": "bearer SJ5sutFdcuFC3b9vXz1DmGQQ6mVZClsQohFORtOjMkGtDZXRuZAzz7WWFY0HvJWz"
}

requisicao = requests.get("http://127.0.0.1:8000/auth/refresh", headers=headers)
print(requisicao)
print(requisicao.json)
