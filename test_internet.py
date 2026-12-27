import socket

host = "1.1.1.1"
port = 443

try: 
    connection = socket.create_connection(
        (host, port),
        timeout=5
    )

    print("Internet connection successful!")

    connection.close()

except OSError as error:
    print(f"Connection failed: {error}")