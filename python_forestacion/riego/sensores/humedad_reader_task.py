from __future__ import annotations

import threading
import time
import random
from typing import Final

from python_forestacion.patrones.observer.observable import Observable
from python_forestacion.constantes import (
    INTERVALO_SENSOR_HUMEDAD,
    SENSOR_HUMEDAD_MIN,
    SENSOR_HUMEDAD_MAX,
)

class HumedadReaderTask(threading.Thread, Observable[float]):
    """
    Hilo que simula un sensor de humedad del suelo.

    Funcionalidad:
        - Genera un valor de humedad (float, %) cada INTERVALO_SENSOR_HUMEDAD segundos.
        - Con probabilidad PROB_HUM_BAJA genera valores por debajo del umbral de riego.
        - Con probabilidad 1 - PROB_HUM_BAJA genera valores en todo el rango posible del sensor.
        - Notifica a todos los observadores suscritos con el valor generado.
        - Corre como hilo daemon para no bloquear la aplicación principal.

    Observadores:
        - Implementa Observable[float], por lo que los observers reciben valores de tipo float.

    Métodos principales:
        run(): Bucle principal del hilo que genera y notifica valores.
        detener(): Señala al hilo para que deje de ejecutarse.
    """

    _NOMBRE: Final[str] = "HumedadReaderTask"

    def __init__(self) -> None:
        """
        Inicializa el hilo de lectura de humedad.

        Configura threading.Thread y Observable, y prepara el evento de detención.
        """
        threading.Thread.__init__(self, name=self._NOMBRE, daemon=True)
        Observable.__init__(self)
        self._detenido = threading.Event()

    def run(self) -> None:
        """
        Bucle principal del hilo.

        Cada INTERVALO_SENSOR_HUMEDAD segundos:
            - Genera un valor de humedad:
                - Por debajo del umbral de riego con probabilidad PROB_HUM_BAJA.
                - En todo el rango del sensor con probabilidad 1 - PROB_HUM_BAJA.
            - Notifica a todos los observadores suscritos con el valor generado.
        """
        from python_forestacion.constantes import (DEBUG_RIEGO, PROB_HUM_BAJA, HUMEDAD_MAX_RIEGO)
        while not self._detenido.is_set():
            if random.random() < PROB_HUM_BAJA:
                valor = round(random.uniform(SENSOR_HUMEDAD_MIN, max(0.0, HUMEDAD_MAX_RIEGO - 1)), 1)
            else:
                valor = round(random.uniform(SENSOR_HUMEDAD_MIN, SENSOR_HUMEDAD_MAX), 1)

            if DEBUG_RIEGO:
                print(f"[HUM]  {valor}%")

            self.notificar_observadores(valor)
            time.sleep(INTERVALO_SENSOR_HUMEDAD)

    def detener(self) -> None:
        """
        Señala al hilo para que se detenga en el próximo ciclo.

        No hace join; quien llame al método puede unirse al hilo si lo desea.
        """
        self._detenido.set()