import http.server
import socketserver
import os

PORT = 8000
os.chdir(os.path.expanduser("~/Desktop"))

Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"### DASHBOARD RODANDO EM: http://localhost:{PORT}/LookingForward.html")
    print("### Abra esse link no seu navegador para evitar erros de conexao.")
    httpd.serve_forever()
