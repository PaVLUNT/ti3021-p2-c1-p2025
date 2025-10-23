class Mascotas:
    def __init__(self, nombre: str, edad: int, especie: str):
        self._nombre: str = nombre
        self._edad: int = edad
        self._especie: str = especie

    def emitirSonido(self):
        print(f"El {self._especie} hace {self.ya}")

class Perro:
    def __init__(self):
        super(Mascotas).__init__
        self.__historial_de_vacunas: list[dict] = []

class Gato:
    def __init__(self):
        super(Mascotas).__init__
        self.__registro_de_esterilizacion: list[dict] = []

class Ave:
    def __init__(self):
        super(Mascotas).__init__
        self.__control_de_vuelo: list[dict] = []
        self.__jaula: str = ""