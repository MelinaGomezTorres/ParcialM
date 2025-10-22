import time

from python_forestacion.constantes import (
    AGUA_INICIAL_PLANTACION,
    THREAD_JOIN_TIMEOUT,
)
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.riego.sensores.temperatura_reader_task import TemperaturaReaderTask
from python_forestacion.riego.sensores.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.control.control_riego_task import ControlRiegoTask
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService

if __name__ == "__main__":
    plantacion = Plantacion(nombre="RiegoAuto", superficie=10000.0, agua=AGUA_INICIAL_PLANTACION)
    ps = PlantacionService()

    ps.plantar(plantacion, "Pino", 2)
    ps.plantar(plantacion, "Lechuga", 3)

    print("\n-- ANTES --")
    print(f"Agua disponible: {plantacion.get_agua_disponible()} L")
    print(f"Cultivos: {len(plantacion.get_cultivos())}")

    t_temp = TemperaturaReaderTask()
    t_hum = HumedadReaderTask()
    ctrl = ControlRiegoTask(t_temp, t_hum, plantacion, ps)

    try:
        t_temp.start()
        t_hum.start()
        ctrl.start()

        time.sleep(8)

    finally:
        ctrl.detener()
        t_temp.detener()
        t_hum.detener()

        ctrl.join(timeout=THREAD_JOIN_TIMEOUT)
        t_temp.join(timeout=THREAD_JOIN_TIMEOUT)
        t_hum.join(timeout=THREAD_JOIN_TIMEOUT)

    print("\n-- DESPUES --")
    print(f"Agua disponible: {plantacion.get_agua_disponible()} L")
    print(f"Cultivos: {len(plantacion.get_cultivos())}")



"""
Smoke Test: Riego automático con hilos y manejo seguro de detención

Objetivo:
    Validar que la Plantación se pueda regar automáticamente usando sensores de
    temperatura y humedad, y un controlador de riego. También comprueba que
    los hilos puedan detenerse correctamente usando un bloque try/finally.

Flujo:
    1. Crear una Plantación con superficie y agua inicial (AGUA_INICIAL_PLANTACION).
    2. Plantar 2 Pinos y 3 Lechugas.
    3. Imprimir agua disponible y cantidad de cultivos antes del riego.
    4. Inicializar hilos de sensores y controlador:
        - TemperaturaReaderTask
        - HumedadReaderTask
        - ControlRiegoTask
    5. Iniciar los hilos dentro de un bloque try.
    6. Dormir 8 segundos para simular la ejecución.
    7. En finally:
        - Detener todos los hilos.
        - Esperar su finalización usando join con timeout.
    8. Imprimir agua disponible y cantidad de cultivos después del riego.

Resultados esperados:
    - Los hilos se ejecutan sin excepciones.
    - El agua disponible disminuye según los riegos automáticos.
    - Cada cultivo absorbe agua según su estrategia.
    - Los hilos se detienen correctamente incluso si ocurre un error durante la ejecución.
"""
