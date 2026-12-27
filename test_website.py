import requests

url = "https://www.google.com"

response = requests.get(url, timeout=5)

print(f"Website: {url}")
print(f"Status Code: {response.status_code}")
print(f"Response Time: {response.elapsed.total_seconds()} seconds")
print(f"Final URL: {response.url}")