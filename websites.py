import requests

def check_website(url):
    
    try:
        # send http request
        response = requests.get(url, timeout=5)
        response.raise_for_status()

        # collect website information
        website_info = {
            "URL": url,
            "Status Code": response.status_code,
            "Response Time (seconds)": response.elapsed.total_seconds(),
            "Final URL": response.url
        }
        
        return website_info

    except requests.exceptions.RequestException as error:
        return {
            "URL": url,
            "Error": str(error)
        }