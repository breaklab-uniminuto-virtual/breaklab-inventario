import unittest
from inventario import reservar

class InventarioTests(unittest.TestCase):
    def test_reserva_normal(self):
        self.assertEqual(reservar(10, 3), 7)
    def test_reserva_total(self):
        self.assertEqual(reservar(10, 10), 0)
    def test_exceso(self):
        with self.assertRaises(ValueError): reservar(10, 11)
    def test_cantidad_cero(self):
        with self.assertRaises(ValueError): reservar(10, 0)
    def test_stock_negativo(self):
        with self.assertRaises(ValueError): reservar(-1, 1)
    def test_tipo_invalido(self):
        with self.assertRaises(ValueError): reservar(10, 2.5)
