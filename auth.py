import requests

url = "http://4.224.186.213/evaluation-service/auth"

payload = {
    "email": "e23cseu1099@bennett.edu.in",
    "name": "gaurav yadav",
    "rollNo": "e23cse1099",
    "accessCode": "TfDxgr",
    "clientID": "2d5d4e46-3791-4eef-8875-b996469493d8",
    "clientSecret": "cTZkQNUpPYpwMYPF"
}

response = requests.post(url, json=payload)

print("Status Code:", response.status_code)
print("Response:")

try:
    print(response.json())
except:
    print(response.text)
    