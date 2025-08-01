# 🔰 START OF SERVER CODE

import socket  # Import Python's built-in socket module to use networking features

# Create a TCP socket (used for web connections)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket to your local computer's address (localhost) and port 8000
server_socket.bind(('localhost', 8000))

# Tell the socket to start listening for 1 connection at a time
server_socket.listen(1)

print("Listening on http://localhost:8000")  # Print message so you know it’s running

# Start a loop that runs forever (until you stop the program)
while True:
    # Accept an incoming connection
    client_connection, client_address = server_socket.accept()

    # Receive data (like the browser’s request), max 1024 bytes
    request = client_connection.recv(1024).decode()
    
    # Print out the request from the browser so you can see it
    print(f"Received request:\n{request}")

    # Create the body of the message (this is what will be sent to the browser)
    json_body = '{"message": "KhyStackzz5x"}'

    # Create a correct HTTP response:
    # Line 1: HTTP version and success status
    # Line 2: Tell the browser it's getting JSON
    # Line 3: Allow any website to access (for APIs)
    # Line 4: Length of the body in characters
    # Line 5: Blank line to separate headers from the body
    # Line 6: The actual message body
    response = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: application/json\r\n"
        "Access-Control-Allow-Origin: *\r\n"
        f"Content-Length: {len(json_body)}\r\n"
        "\r\n"
        f"{json_body}"
    )

    # Send the response to the browser
    client_connection.sendall(response.encode())

    # Close the connection after sending the response
    client_connection.close()

# 🔚 END OF SERVER CODE


