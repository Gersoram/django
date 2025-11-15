from django.test import TestCase

# Create your tests here.
class TuModeloTest(TestCase):
    def test_crear_modelo(self):
        modelo = TuModelo(nombre="Test", descripcion="Descripción")
        self.assertEqual(modelo.nombre, "Test")