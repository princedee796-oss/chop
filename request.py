import requests
import json
respond = requests.get("https://jsonplaceholder.typicode.com/users")
data =respond.json()
file= open("data.json","w+")
json.dump(data,file,indent=4)
file.seek(0)
savedata= json.load()
print(savedata)