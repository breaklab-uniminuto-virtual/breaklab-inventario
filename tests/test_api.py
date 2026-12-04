import json
import threading
import unittest
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer
from app import Handler

class APITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.url = f'http://127.0.0.1:{cls.server.server_port}'
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown(); cls.server.server_close(); cls.thread.join()
    def post(self, stock, cantidad):
        req = Request(self.url + '/api/reservar', data=json.dumps({'stock':stock,'cantidad':cantidad}).encode(), headers={'Content-Type':'application/json'})
        try:
            with urlopen(req, timeout=3) as r: return r.status, json.load(r)
        except HTTPError as e:
            with e: return e.code, json.load(e)
    def test_health(self):
        with urlopen(self.url+'/health', timeout=3) as r:
            self.assertEqual((r.status, json.load(r)), (200, {'status':'ok'}))
    def test_pagina(self):
        with urlopen(self.url+'/', timeout=3) as r:
            self.assertIn(b'BREAKLAB', r.read())
    def test_reserva_total_http(self):
        self.assertEqual(self.post(10,10), (200, {'restante':0}))
    def test_exceso_http(self):
        self.assertEqual(self.post(10,11)[0], 409)
    def test_datos_invalidos_http(self):
        self.assertEqual(self.post(10,0)[0], 400)
