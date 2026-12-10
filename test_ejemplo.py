import unittest
from ejemplo import calcular_promedio, determinar_estado


class PruebasPrograma(unittest.TestCase):

    def test_promedio(self):
        resultado = calcular_promedio(15, 12, 18)
        self.assertEqual(resultado, 15)

    def test_aprobado(self):
        resultado = determinar_estado(15)
        self.assertEqual(resultado, "APROBADO")

    def test_desaprobado(self):
        resultado = determinar_estado(8)
        self.assertEqual(resultado, "DESAPROBADO")


if __name__ == "__main__":
    unittest.main()
