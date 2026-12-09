
import requests

# response = requests.get("https://jsonplaceholder.typicode.com/todos/1")

url="https://jsonplaceholder.typicode.com/todos"
# def fetch(url):
#     try:
#         response = requests.get(url, timeout=5)
#     except requests.exceptions.RequestException as e:
#         print("Request failed:", e)
#         return None
#     if response.status_code != 200:
#         print("Failed with", response.status_code)
#         return None
#     return response.json()

par={"id": 1,
    "title": "Updated title",
    "completed": True
}

r=requests.put(url + "/1", json=par, timeout=5)      # replace the whole item
print(r.status_code)
print(r.json()["title"])  # Will show your updated title
print(r.elapsed.total_seconds())

response=requests.get(url+"/1",timeout=5)       #this will not show any change 
data=response.json()
print(data["title"])
print(r.elapsed.total_seconds())

p=requests.patch(url + "/1", json={"title": "x"}, timeout=5)   # change one field
print(p.status_code)
print(r.elapsed.total_seconds())

c=requests.delete(url + "/1", timeout=5)               # remove
print(c.status_code)
print(r.elapsed.total_seconds())

#print(c.json()["title"])   give error
