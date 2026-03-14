from modelos.visitante import Visitante


class VisitaServicio:
    """Contiene la lógica del negocio: agregar y listar visitantes."""

    def __init__(self):
        self._visitantes: list[Visitante] = []

    def agregar_visitante(self, cedula: str, nombre: str, motivo: str) -> tuple[bool, str]:
        """
        Registra un nuevo visitante.
        Retorna (éxito: bool, mensaje: str).
        """
        cedula = cedula.strip()
        nombre = nombre.strip()
        motivo = motivo.strip()

        if not cedula or not nombre or not motivo:
            return False, "Todos los campos son obligatorios."

        if not cedula.isdigit():
            return False, "La cédula debe contener solo números."

        if any(v.cedula == cedula for v in self._visitantes):
            return False, f"Ya existe un visitante con la cédula {cedula}."

        visitante = Visitante(cedula, nombre, motivo)
        self._visitantes.append(visitante)
        return True, "Visitante registrado correctamente."

    def listar_visitantes(self) -> list[Visitante]:
        """Retorna la lista completa de visitantes registrados."""
        return list(self._visitantes)

    def total_visitantes(self) -> int:
        """Retorna el número total de visitantes registrados."""
        return len(self._visitantes)
