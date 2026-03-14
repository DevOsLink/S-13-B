class Visitante:
    """Representa los datos de un visitante de la oficina."""

    def __init__(self, cedula: str, nombre: str, motivo: str):
        self.cedula = cedula
        self.nombre = nombre
        self.motivo = motivo
    
    @property
    def cedula(self):
        return self._cedula
    
    @cedula.setter
    def cedula(self, value):
        self._cedula = value.strip()
    
    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, value):
        self._nombre = value.strip()

    @property
    def motivo(self):
        return self._motivo

    @motivo.setter
    def motivo(self, value):
        self._motivo = value.strip()


    def __repr__(self):
        return f"Visitante(cedula={self.cedula}, nombre={self.nombre}, motivo={self.motivo})"
