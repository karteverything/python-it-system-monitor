from websites import check_website

url = "https://www.google.com"

info = check_website(url)

for key, value in info.items():
    print(f"{key}: {value}")