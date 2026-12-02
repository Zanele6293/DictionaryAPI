
import requests

url = "https://api.dictionaryapi.dev/api/v2/entries/en/python"
response=requests.get(url)

print("Status Code:", response.status_code)
print(response.text[:300])

