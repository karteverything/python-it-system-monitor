from network import check_internet_connection

status = check_internet_connection()

if status:
    print("Intenet connection: Available")
else:
    print("Internet connection: Unavailable")