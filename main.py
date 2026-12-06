"""Example student registry with unique IDs."""

class Registro:
    def __init__(self): self.alumnos = {}
    def agregar(self, codigo, nombre):
        if codigo in self.alumnos or not str(codigo).strip() or not nombre.strip(): raise ValueError('Registro inválido')
        self.alumnos[codigo]=nombre.strip()
    def listar(self): return sorted(self.alumnos.items(), key=lambda x:str(x[0]))
