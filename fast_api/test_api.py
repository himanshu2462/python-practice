import requests


r=requests.get("http://127.0.0.1:8000/square?n=5",timeout=5)
print(r.json())