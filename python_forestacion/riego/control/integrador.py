"""
Archivo integrador generado automaticamente
Directorio: /home/melina/ParcialMendoza/python_forestacion/riego/control
Fecha: 2025-10-22 08:23:18
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: _init_.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/riego/control/_init_.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: control_riego_task.py
# Ruta: /home/melina/ParcialMendoza/python_forestacion/riego/control/control_riego_task.py
# ================================================================================

from __future__ import annotations

import threading
import time
from datetime import date
from typing import Optional, Final, TYPE_CHECKING

from python_forestacion.patrones.observer.observer import Observer
from python_forestacion.constantes import (
    TEMP_MIN_RIEGO,
    TEMP_MAX_RIEGO,
    HUMEDAD_MAX_RIEGO,
    INTERVALO_CONTROL_RIEGO,
    THREAD_JOIN_TIMEOUT,
)

if TYPE_CHECKING:
    from python_forestacion.riego.sensores.temperatura_reader_task import TemperaturaReaderTask
    from python_forestacion.riego.sensores.humedad_reader_task import HumedadReaderTask
    from python_forestacion.entidades.terrenos.plantacion import Plantacion
    from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService


class _TempObserver(Observer[float]):
    """
    Observer adaptador para recibir eventos de temperatura.

    Actualiza el atributo `_ultima_temperatura` del ControlRiegoTask padre
    con cada nuevo valor recibido.
    """
    def __init__(self, parent: "ControlRiegoTask") -> None:
        self._parent = parent

    def actualizar(self, evento: float) -> None:
        self._parent._ultima_temperatura = evento


class _HumObserver(Observer[float]):
    """
    Observer adaptador para recibir eventos de humedad.

    Actualiza el atributo `_ultima_humedad` del ControlRiegoTask padre
    con cada nuevo valor recibido.
    """
    def __init__(self, parent: "ControlRiegoTask") -> None:
        self._parent = parent

    def actualizar(self, evento: float) -> None:
        self._parent._ultima_humedad = evento


class ControlRiegoTask(threading.Thread):
    """
    Hilo que controla automáticamente el riego de una plantación.

    Funciona observando sensores de temperatura y humedad mediante adapters,
    y riega la plantación si se cumplen las condiciones:
        TEMP_MIN_RIEGO <= temperatura <= TEMP_MAX_RIEGO
        humedad < HUMEDAD_MAX_RIEGO

    Parámetros:
        sensor_temperatura: Fuente de eventos de temperatura.
        sensor_humedad: Fuente de eventos de humedad.
        plantacion: Plantación a controlar.
        plantacion_service: Servicio que ejecuta la acción de riego.

    Funcionalidad:
        - Mantiene los últimos valores de temperatura y humedad recibidos.
        - Revisa periódicamente si las condiciones de riego se cumplen.
        - Invoca el método `regar` del servicio de plantación si corresponde.
        - Corre en un hilo daemon para no bloquear la aplicación principal.

    Métodos principales:
        run(): Bucle principal del hilo que controla el riego.
        detener(): Señala al hilo que debe detenerse.
    """

    _NOMBRE: Final[str] = "ControlRiegoTask"

    def __init__(
        self,
        sensor_temperatura: "TemperaturaReaderTask",
        sensor_humedad: "HumedadReaderTask",
        plantacion: "Plantacion",
        plantacion_service: "PlantacionService",
    ) -> None:
        """
        Inicializa el hilo de control de riego.

        Configura observers para temperatura y humedad y prepara la suscripción
        a los sensores correspondientes.
        """
        super().__init__(name=self._NOMBRE, daemon=True)
        self._detenido = threading.Event()

        self._sensor_temp = sensor_temperatura
        self._sensor_hum = sensor_humedad
        self._plantacion = plantacion
        self._service = plantacion_service

        self._ultima_temperatura: Optional[float] = None
        self._ultima_humedad: Optional[float] = None

        self._obs_temp = _TempObserver(self)
        self._obs_hum = _HumObserver(self)

        self._sensor_temp.agregar_observador(self._obs_temp)
        self._sensor_hum.agregar_observador(self._obs_hum)

    def run(self) -> None:
        """
        Bucle principal del hilo.

        Cada INTERVALO_CONTROL_RIEGO segundos:
            - Obtiene los últimos valores de temperatura y humedad.
            - Evalúa si se cumplen las condiciones de riego.
            - Ejecuta `regar` si corresponde.
        """
        from python_forestacion.constantes import DEBUG_RIEGO
        while not self._detenido.is_set():
            try:
                t = self._ultima_temperatura
                h = self._ultima_humedad
                if DEBUG_RIEGO:
                    print(f"[CTRL] T={t}°C  H={h}%  (minT={TEMP_MIN_RIEGO}, maxT={TEMP_MAX_RIEGO}, maxH={HUMEDAD_MAX_RIEGO})")

                puede = (
                    t is not None and h is not None
                    and TEMP_MIN_RIEGO <= t <= TEMP_MAX_RIEGO
                    and h < HUMEDAD_MAX_RIEGO
                )
                if puede:
                    if DEBUG_RIEGO:
                        print("[CTRL] Condición cumplida -> REGAR()")
                    self._service.regar(self._plantacion)
                else:
                    if DEBUG_RIEGO:
                        print("[CTRL] Condición NO cumplida")
            except Exception as exc:
                print(f"[WARN] ControlRiegoTask: {exc}")
            finally:
                time.sleep(INTERVALO_CONTROL_RIEGO)
    
    def detener(self) -> None:
        """
        Señala al hilo para que se detenga en el próximo ciclo.

        No hace `join()`; quien llame al método puede unirse al hilo con timeout.
        """
        self._detenido.set()


