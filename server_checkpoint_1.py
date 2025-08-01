import socket
import os
import urllib.parse
 
 
ROUTES = {}

def route(path):
    def decorator(func):
        ROUTES[path] = func
        return func
    return decorator

# this function gets text files from the folder that server.py is in.
def get_file(filename, content_type="text/html"):
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_dir, filename)
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        return f"HTTP/1.1 200 OK\nContent-Type: {content_type}\n\n{content}"
    except Exception:
        return "HTTP/1.1 500 INTERNAL SERVER ERROR\n\nError loading file: " + filename

# this function gets image files from the folder that server.py is in.
def get_image(filename, content_type="image/png"):
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_dir, filename)
        with open(file_path, "rb") as f:
            content = f.read()
        header = f"HTTP/1.1 200 OK\nContent-Type: {content_type}\n\n".encode("utf-8")
        return header + content
    except Exception:
        return b"HTTP/1.1 500 INTERNAL SERVER ERROR\n\nError loading file: " + filename.encode("utf-8")

def parse_form_data(request):
    try:
        body = request.split('\r\n\r\n', 1)[1]
    except (IndexError, AttributeError):
        return {}
    return dict(urllib.parse.parse_qsl(body))

# PAGE ROUTES 
# These routes serve the pages.

@route("/") # <- This line is called a decorator. It tells the server this function handles the route "/".
def home():
    return get_file("index.html")

@route("/about") # <- This line tells the server this function handles the route "/about".
def about():
    return get_file("about.html")

@route("/login")
def login_page():
    return get_file("login.html")

# ROUTES FOR STATIC FILES

# This route serves the CSS file that styles the HTML pages.
@route("/style.css")
def css():
    return get_file("style.css", content_type="text/css")

# This route serves the JavaScript file that contains the client-side (user/frontend) logic.
@route("/script.js")
def js():
    return get_file("script.js", content_type="application/javascript")

# This route serves the small icon that appears in the browser tab.
# It's called a favicon.
@route("/favicon.ico")
def favicon():
    return get_image("favicon.ico", content_type="image/x-icon")

# Router function
# This function decides which route handler to call based on the request route.
def handle_request(request):
    try:
        path = request.split(" ")[1]
    except IndexError:
        path = "/"
    handler = ROUTES.get(path)
    if handler:
        if "/api" in path:
            return handler(request)
        else:
            return handler()
    else:
        return "HTTP/1.1 404 NOT FOUND\n\nPage not found."

  
def start_server(host='localhost', port=8080):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(5)
    print(f"Serving on http://{host}:{port}")
    while True:
        client_socket, addr = server_socket.accept()
        request = client_socket.recv(1024).decode('utf-8')
        print(f"\nReceived request:\n{request}")
        response = handle_request(request)
        if isinstance(response, bytes):
            client_socket.sendall(response)
        else:
            client_socket.sendall(response.encode('utf-8'))
        client_socket.close()

if __name__ == "__main__":
    start_server()
