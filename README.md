# Actividad Final Corte #1 - Programación Orientada a Objetos

Este repositorio contiene la solución de la actividad de profundización en Python, centrada en los fundamentos de la Programación Orientada a Objetos (POO).

## Analogía Elegida: Sistema de Vehículos Inteligentes
Para cumplir con los requisitos de la actividad, se ha modelado un **Carro Inteligente** que integra diferentes sistemas mediante herencia múltiple y protección de datos.

### Conceptos Aplicados:
* **Abstracción:** Uso de la clase base `Vehiculo` con el módulo `abc`.
* **Herencia Múltiple:** La clase final combina un vehículo base con un sistema de GPS y un equipo de sonido.
* **Encapsulamiento:** Control de acceso al atributo de velocidad mediante decoradores `@property` y `@setter`, incluyendo validaciones para evitar valores negativos.
* **Polimorfismo:** Implementación de métodos abstractos que se comportan según los datos de cada instancia.

---

## Estructura del Proyecto
El código se encuentra organizado en módulos para asegurar la limpieza y reutilización del código:

1.  `vehiculo.py`: Definición de la clase abstracta y métodos obligatorios.
2.  `sistemas.py`: Clases independientes de apoyo (GPS y Audio).
3.  `main.py`: Clase final `Carro`, lógica de herencia y script de pruebas.

---

## Instrucciones de Ejecución
1.  Asegúrese de tener instalada una versión reciente de **Python 3.x**.
2.  Descargue los tres archivos (`vehiculo.py`, `sistemas.py`, `main.py`) y manténgalos en la misma carpeta.
3.  Desde la terminal, ejecute el archivo principal:

```bash
python main.py