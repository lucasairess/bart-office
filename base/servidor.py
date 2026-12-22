"""Mostra o escritório e o estado dos agentes. Atende só este computador."""
import json, os, pathlib, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

AQUI = pathlib.Path(__file__).resolve().parent
PORTA = int(os.environ.get("PORTA", 8150))
VALIDADE = 30 * 60  # sem notícia por 30 minutos, o agente volta a "livre"


def estado():
    equipe = json.loads((AQUI / "equipe.json").read_text("utf-8"))
    for a in equipe:
        a.update(status="livre", faz="")
        try:
            d = json.loads((AQUI / "estado" / f"{a['id']}.json").read_text("utf-8"))
        except (OSError, ValueError):
            continue
        if time.time() - d.get("desde", 0) < VALIDADE:
            a.update(status=d.get("status", "livre"), faz=d.get("faz", ""))
    return equipe


class Pagina(BaseHTTPRequestHandler):
    def do_GET(self):
        # recusa outros endereços, para nenhum site aberto no navegador ler o estado
        if self.headers.get("Host") not in (f"127.0.0.1:{PORTA}", f"localhost:{PORTA}"):
            return self.send_error(403)
        if self.path == "/":
            corpo, tipo = (AQUI / "index.html").read_bytes(), "text/html; charset=utf-8"
        elif self.path == "/estado":
            corpo, tipo = json.dumps(estado(), ensure_ascii=False).encode(), "application/json; charset=utf-8"
        else:
            return self.send_error(404)
        self.send_response(200)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.end_headers()
        self.wfile.write(corpo)

    def log_message(self, *_):
        pass


if __name__ == "__main__":
    print(f"Escritório em http://127.0.0.1:{PORTA}  (Ctrl+C para fechar)")
    try:
        ThreadingHTTPServer(("127.0.0.1", PORTA), Pagina).serve_forever()
    except KeyboardInterrupt:
        pass
