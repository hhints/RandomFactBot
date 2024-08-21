import requests

url="https://opentdb.com/api.php?amount=1"

respose=requests.get(url)
result=respose.json()

qres=result["results"][0]["question"]
ansRes=result["results"][0]["correct_answer"]
print(f"{qres} {ansRes}")

#print(respose.json())