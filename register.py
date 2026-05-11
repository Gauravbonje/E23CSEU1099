import requests

url = "http://4.224.186.213/evaluation-service/register"

payload = {
    "email": "e23cseu1099@bennett.edu.in",
    "name": "Gaurav Yadav",
    "mobileNo": "8787236301",
    "githubUsername": "Gauravbonje",
    "rollNo": "e23cse1099",
    "accessCode": "TfDxgr"
}

try:
    response = requests.post(url, json=payload)

    print("Status Code:", response.status_code)
    print("Raw Response:")
    print(response.text)

    if response.headers.get("content-type", "").startswith("application/json"):
        print(response.json())

except Exception as e:
    print("Error:", str(e))