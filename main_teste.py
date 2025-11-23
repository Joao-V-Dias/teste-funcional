import unittest
from main import calcular_total_com_desconto

class TesteLoja(unittest.TestCase):

    def test_compra_sem_desconto(self):
        entrada = 80
        esperado = 80
        resultado = calcular_total_com_desconto(entrada)
        
        print(f"\n✓ Teste - Sem Desconto")
        print(f"  Entrada: R$ {entrada}")
        print(f"  Esperado: R$ {esperado}")
        print(f"  Resultado: R$ {resultado}")
        
        self.assertEqual(resultado, esperado, 
                         f"Erro: O valor deveria ser {esperado} (sem desconto)")

    def test_compra_com_desconto(self):
        entrada = 200
        desconto_percentual = 10
        esperado = 180
        resultado = calcular_total_com_desconto(entrada)
        
        print(f"\n✓ Teste - Com Desconto")
        print(f"  Entrada: R$ {entrada}")
        print(f"  Desconto: {desconto_percentual}%")
        print(f"  Esperado: R$ {esperado}")
        print(f"  Resultado: R$ {resultado}")
        
        self.assertEqual(resultado, esperado, 
                         f"Erro: O valor deveria ser {esperado} (com 10% de desconto)")

    def test_limite_exato(self):
        entrada = 100
        esperado = 90
        resultado = calcular_total_com_desconto(entrada)
        
        print(f"\n✓ Teste - Limite Exato (100)")
        print(f"  Entrada: R$ {entrada}")
        print(f"  Esperado: R$ {esperado} (desconto a partir de 100)")
        print(f"  Resultado: R$ {resultado}")
        
        self.assertEqual(resultado, esperado, 
                         f"Erro: {entrada} ainda não deve ter desconto")

if __name__ == '__main__':
    unittest.main(verbosity=2)