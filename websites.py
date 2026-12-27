import requests

def check_website(url):
    response = requests.get(url, timeout=5)

    website_info = {
        "URL": url,
        "Status Code": response.status_code,
        "Response Time (seconds)": response.elapsed.total_seconds(),
        "Final URL": response.url
    }

    return website_info