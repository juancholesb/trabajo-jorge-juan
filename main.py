from vehiculo import Vehiculo
from sistemas import SistemaGPS, SistemaAudio

class Carro(Vehiculo, SistemaGPS, SistemaAudio):
    def __init__(self, marca, modelo, ubicacion, volumen, velocidad):
        Vehiculo.__init__(self, marca, modelo)
        SistemaGPS.__init__(self, ubicacion)
        SistemaAudio.__init__(self, volumen)
        self._velocidad = 0
        self.velocidad = velocidad 

    def mover(self):
        return f"El {self.marca} se mueve a {self._velocidad} km/h"

    def __str__(self):
        return f"{self.marca} {self.modelo}"

    @property
    def velocidad(self):
        return self._velocidad

    @velocidad.setter
    def velocidad(self, valor):
        if valor < 0:
            print(f"Error: {valor} es una velocidad negativa inválida.")
        else:
            self._velocidad = valor

if __name__ == "__main__":
    
    c1 = Carro("Toyota", "Corolla", "Riohacha", 10, 60)
    c2 = Carro("Mazda", "3", "Santa Marta", 8, 80)
    c3 = Carro("Chevrolet", "Spark", "Maicao", 5, 40)

    print(" PRUEBAS DE SISTEMA ")
    for c in [c1, c2, c3]:
        print(f"Vehículo: {c}")
        print(c.mover())
        print(c.mostrar_ubicacion())
        print("-" * 20)

    print(" PRUEBA DE ENCAPSULAMIENTO ")
    print(f"Velocidad actual: {c1.velocidad} km/h")
    c1.velocidad = -20  
    print(f"Velocidad tras error: {c1.velocidad} km/h")
    c1.velocidad = 100  
    print(f"Nueva velocidad: {c1.velocidad} km/h")