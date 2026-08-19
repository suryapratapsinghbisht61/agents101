import requests
def usid(user_id):
    response=requests.get(f"https://jsonplaceholder.typicode.com/users/{user_id}")
    return response.json()

user=usid(1)
print(user["name"])
