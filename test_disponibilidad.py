import unittest
from disponibilidad import calcular


class Disponibilidad(unittest.TestCase):
    def test_solapes(self):
        self.assertEqual(calcular(100, [(20, 40), (10, 30), (11, 12)]), (30, 70))

    def test_extremos(self):
        self.assertEqual(calcular(60, []), (0, 100))
        self.assertEqual(calcular(60, [(0, 10), (10, 60)]), (60, 0))

    def test_invalidos(self):
        for datos in [(0, []), (60, [(20, 10)]), (60, [(0, 61)])]:
            with self.assertRaises(ValueError):
                calcular(*datos)
