import unittest

# Simulamos la función sin necesidad de internet
def get_data_simulada():
    return {"id": 1, "username": "usuario_test"}

class TestExamen(unittest.TestCase):
    def test_tipo(self):
        # Verifica que sea un diccionario
        self.assertIsInstance(get_data_simulada(), dict)
        
    def test_id(self):
        # Verifica que el ID sea 1
        self.assertEqual(get_data_simulada()['id'], 1)

if __name__ == '__main__':
    unittest.main()
