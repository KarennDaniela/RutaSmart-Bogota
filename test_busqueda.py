
import unittest
from busqueda import buscar_ruta


class TestBusqueda(unittest.TestCase):

    def test_ruta_directa(self):
        resultado = buscar_ruta("Portal Norte", "Portal Sur")

        self.assertIsNotNone(resultado)
        self.assertEqual(resultado["tiempo"], 59)
        self.assertEqual(resultado["transbordos"], 0)

    def test_hora_pico(self):
        resultado = buscar_ruta(
            "Portal Norte", "Portal Sur", hora_pico=True
        )

        self.assertEqual(resultado["tiempo"], 79)

    def test_transbordos(self):
        resultado = buscar_ruta(
            "Portal Sur", "Universidades", "transbordos"
        )

        self.assertEqual(resultado["transbordos"], 1)
        self.assertEqual(resultado["tiempo"], 105)

    def test_estacion_cerrada(self):
        resultado = buscar_ruta(
            "Portal Sur", "Universidades", cierre=True
        )

        self.assertIsNone(resultado)

    def test_estacion_invalida(self):
        resultado = buscar_ruta(
            "Estacion inexistente", "Portal Sur"
        )

        self.assertIsNone(resultado)


if __name__ == "__main__":
    unittest.main()
