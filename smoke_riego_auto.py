import time

from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.riego.sensores.temperatura_reader_task import TemperaturaReaderTask
from python_forestacion.riego.sensores.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.control.control_riego_task import ControlRiegoTask
from python_forestacion.constantes import THREAD_JOIN_TIMEOUT

ps = PlantacionService()
plantacion = Plantacion(nombre="Finca Auto", superficie=1000.0, agua=500)

ps.plantar(plantacion, "Pino", 2)
ps.plantar(plantacion, "Lechuga", 3)

print("\n-- ANTES --")
print(f"Agua disponible: {plantacion.get_agua_disponible()} L")
print(f"Cultivos: {len(plantacion.get_cultivos())}")

t_temp = TemperaturaReaderTask()
t_hum = HumedadReaderTask()

control = ControlRiegoTask(t_temp, t_hum, plantacion, ps)

t_temp.start()
t_hum.start()
control.start()

time.sleep(12)

t_temp.detener()
t_hum.detener()
control.detener()

t_temp.join(timeout=THREAD_JOIN_TIMEOUT)
t_hum.join(timeout=THREAD_JOIN_TIMEOUT)
control.join(timeout=THREAD_JOIN_TIMEOUT)

print("\n-- DESPUES --")
print(f"Agua disponible: {plantacion.get_agua_disponible()} L")
print(f"Cultivos: {len(plantacion.get_cultivos())}")



"""
Smoke Test: Riego automático con sensores de temperatura y humedad

Propósito:
    Verificar que la Plantación pueda regarse automáticamente usando hilos (threads)
    que leen sensores de temperatura y humedad, y que el control de riego reaccione
    a esos datos. También valida que los cultivos absorban agua y que se pueda
    consultar el estado de la plantación antes y después del riego.

Flujo del test:
    1. Crear una Plantación con superficie y agua inicial.
    2. Plantar 2 Pinos y 3 Lechugas.
    3. Imprimir agua disponible y cantidad de cultivos antes del riego.
    4. Inicializar hilos:
        - TemperaturaReaderTask (sensor de temperatura)
        - HumedadReaderTask (sensor de humedad)
        - ControlRiegoTask (control de riego automático)
    5. Iniciar los hilos.
    6. Dormir 12 segundos para simular ejecución de sensores y control.
    7. Detener todos los hilos.
    8. Esperar la terminación de cada hilo usando join con timeout.
    9. Imprimir agua disponible y cantidad de cultivos después del riego.

Resultado esperado:
    - Los hilos deben ejecutarse sin errores.
    - Agua de la plantación debe disminuir según riegos automáticos.
    - Cada cultivo debe aumentar su agua almacenada según su Strategy.
    - No debe haber pérdida de cultivos ni errores de concurrencia.
    - Se puede mostrar correctamente la información de la plantación antes y después.
"""
