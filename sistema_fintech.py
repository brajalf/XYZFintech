class MotorDeRiesgo:
    def __init__(self, score_minimo=650, ingreso_minimo=1500000):
        # Configuracion de las reglas de negocio del banco
        self.score_minimo = score_minimo
        self.ingreso_minimo = ingreso_minimo

    def evaluar_solicitud(self, cliente):
        """
        Evalua la solicitud de credito basada en el perfil financiero del cliente.
        """
        nombre = cliente.get("nombre", "Cliente Desconocido")
        
        # 1. Validacion de Antecedentes (Filtro critico)
        if cliente.get("faltas_graves", True):
            return {
                "cliente": nombre,
                "aprobado": False, 
                "motivo": "Rechazo automatico: Presenta antecedentes legales o disciplinarios."
            }

        # 2. Validacion de Score Crediticio
        if cliente.get("score", 0) < self.score_minimo:
            return {
                "cliente": nombre,
                "aprobado": False, 
                "motivo": f"Rechazo: Score crediticio ({cliente.get('score')}) menor al minimo exigido ({self.score_minimo})."
            }

        # 3. Validacion de Ingresos Minimos
        ingreso = cliente.get("ingreso", 0)
        if ingreso < self.ingreso_minimo:
            return {
                "cliente": nombre,
                "aprobado": False, 
                "motivo": "Rechazo: Ingresos no cumplen la politica base de la entidad."
            }

        # 4. Validacion de Capacidad de Endeudamiento (Max 40% del ingreso)
        deudas = cliente.get("deudas_actuales", 0)
        capacidad_endeudamiento = ingreso * 0.40
        
        if deudas > capacidad_endeudamiento:
            return {
                "cliente": nombre,
                "aprobado": False, 
                "motivo": "Rechazo: Nivel de endeudamiento supera el 40% permitido."
            }

        # Si pasa todas las validaciones, se aprueba y se calcula un monto sugerido
        monto_sugerido = (capacidad_endeudamiento - deudas) * 12
        return {
            "cliente": nombre,
            "aprobado": True, 
            "motivo": "Credito Aprobado: Cumple con todas las politicas de riesgo.",
            "monto_sugerido": round(monto_sugerido, 2)
        }