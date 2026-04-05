class SistemaGPS:
    def __init__(self, ubicacion):
        self.ubicacion = ubicacion

    def mostrar_ubicacion(self):
        return f"Ubicación: {self.ubicacion}"

class SistemaAudio:
    def __init__(self, volumen):
        self.volumen = volumen

    def subir_volumen(self):
        self.volumen += 1
        return f"Volumen: {self.volumen}"