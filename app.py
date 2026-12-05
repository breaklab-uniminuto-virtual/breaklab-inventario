"""Servidor de demostración; no apto para producción."""
import argparse
import json
import mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from inventario import reservar

BASE_DIR = Path(__file__).parent
WEB_DIR = BASE_DIR / 'web'
INDEX_FILE = WEB_DIR / 'index.html'


class Handler(BaseHTTPRequestHandler):
    def send_data(self, status, data, content_type='application/json; charset=utf-8'):
        body = json.dumps(data, ensure_ascii=False).encode() if isinstance(data, dict) else data
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def serve_file(self, file_path: Path):
        if not file_path.is_file():
            self.send_data(404, {'error': 'Ruta no encontrada'})
            return

        mime_type, _ = mimetypes.guess_type(file_path.name)
        mime_type = mime_type or 'application/octet-stream'
        if mime_type.startswith('text/') or mime_type in {'image/svg+xml', 'application/javascript'}:
            mime_type = f'{mime_type}; charset=utf-8'

        self.send_data(200, file_path.read_bytes(), mime_type)

    def do_GET(self):
        path = urlparse(self.path).path

        if path == '/':
            self.serve_file(INDEX_FILE)
            return

        if path == '/health':
            self.send_data(200, {'status': 'ok'})
            return

        if path.startswith('/web/'):
            file_path = (BASE_DIR / path.lstrip('/')).resolve()
            try:
                file_path.relative_to(WEB_DIR.resolve())
            except ValueError:
                self.send_data(404, {'error': 'Ruta no encontrada'})
                return

            self.serve_file(file_path)
            return

        self.send_data(404, {'error': 'Ruta no encontrada'})

    def do_POST(self):
        if self.path != '/api/reservar':
            self.send_data(404, {'error': 'Ruta no encontrada'})
            return
        try:
            size = int(self.headers.get('Content-Length', '0'))
            if not 0 < size <= 4096:
                raise ValueError('Tamaño inválido')
            data = json.loads(self.rfile.read(size))
            stock, cantidad = data['stock'], data['cantidad']
            if type(stock) is not int or type(cantidad) is not int or stock < 0 or cantidad <= 0:
                raise ValueError('Datos inválidos')
        except (ValueError, TypeError, KeyError):
            self.send_data(400, {'error': 'Stock entero no negativo y cantidad entera positiva requeridos'})
            return
        try:
            restante = reservar(stock, cantidad)
        except ValueError as exc:
            self.send_data(409, {'error': str(exc)})
            return
        self.send_data(200, {'restante': restante})


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=8000)
    args = parser.parse_args()
    with ThreadingHTTPServer((args.host, args.port), Handler) as server:
        print(f'BREAKLAB: http://localhost:{args.port}', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass