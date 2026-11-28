"""Простий локальний HTTP-сервер для перегляду сайту."""

from http.server import HTTPServer, SimpleHTTPRequestHandler

HOST = "127.0.0.1"
PORT = 8000


if __name__ == "__main__":
    print(f"Сайт доступний за адресою: http://localhost:{PORT}")
    print("Для зупинки сервера натисніть Ctrl+C.")

    server = HTTPServer((HOST, PORT), SimpleHTTPRequestHandler)
    server.serve_forever()
