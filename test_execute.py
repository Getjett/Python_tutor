import requests

url = "http://localhost:8000/api/execute"
code = """
print("Hello from test execution!")
import sys
print("Error output", file=sys.stderr)
"""

payload = {"code": code}
try:
    response = requests.post(url, json=payload)
    print("Status Code:", response.status_code)
    print("Response JSON:", response.json())
except Exception as e:
    print("Request failed:", e)
