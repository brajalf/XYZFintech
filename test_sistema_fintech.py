import unittest
from sistema_fintech import MotorDeRiesgo

class TestMotorDeRiesgo(unittest.TestCase):

    def setUp(self):
        # Esta funcion se ejecuta antes de cada prueba. Instanciamos nuestro sistema.
        self.motor = MotorDeRiesgo()
        print("\n" + "="*60)

    def test_cp001_cliente_ideal(self):
        print("INICIANDO CP-001: Validacion de Cliente con perfil ideal")
        # Datos de entrada
        cliente = {
            "nombre": "Ana Gomez",
            "score": 750,
            "ingreso": 3000000,
            "deudas_actuales": 500000, # Menos del 40% de su ingreso
            "faltas_graves": False
        }
        
        print(f" -> Datos de entrada: {cliente}")
        print(" -> Resultado Esperado: Aprobado (True)")
        
        # Ejecucion
        resultado = self.motor.evaluar_solicitud(cliente)
        print(f" -> Resultado Obtenido: {resultado['aprobado']} | Motivo: {resultado['motivo']}")
        
        # Validacion (Assertion)
        self.assertTrue(resultado["aprobado"])

    def test_cp002_rechazo_por_score(self):
        print("INICIANDO CP-002: Validacion de rechazo por score bajo")
        # Datos de entrada
        cliente = {
            "nombre": "Carlos Perez",
            "score": 600, # Menor a 650
            "ingreso": 4000000,
            "deudas_actuales": 200000,
            "faltas_graves": False
        }
        
        print(f" -> Datos de entrada: {cliente}")
        print(" -> Resultado Esperado: Rechazado (False) por score insuficiente")
        
        # Ejecucion
        resultado = self.motor.evaluar_solicitud(cliente)
        print(f" -> Resultado Obtenido: {resultado['aprobado']} | Motivo: {resultado['motivo']}")
        
        # Validacion (Assertion)
        self.assertFalse(resultado["aprobado"])
        self.assertIn("Score crediticio", resultado["motivo"])

    def test_cp003_rechazo_por_endeudamiento(self):
        print("INICIANDO CP-003: Validacion de rechazo por alto endeudamiento")
        # Datos de entrada
        cliente = {
            "nombre": "Luis Ramirez",
            "score": 800,
            "ingreso": 2000000,
            "deudas_actuales": 1500000, # Supera el 40% (800,000)
            "faltas_graves": False
        }
        
        print(f" -> Datos de entrada: {cliente}")
        print(" -> Resultado Esperado: Rechazado (False) por endeudamiento > 40%")
        
        # Ejecucion
        resultado = self.motor.evaluar_solicitud(cliente)
        print(f" -> Resultado Obtenido: {resultado['aprobado']} | Motivo: {resultado['motivo']}")
        
        # Validacion (Assertion)
        self.assertFalse(resultado["aprobado"])
        self.assertIn("endeudamiento", resultado["motivo"])

if __name__ == '__main__':
    # Ejecutar las pruebas sin la salida corta por defecto, para ver bien los prints
    unittest.main(verbosity=0)