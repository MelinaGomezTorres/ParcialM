from __future__ import annotations
from typing import Generic, List, TypeVar
from threading import Lock
from abc import ABC

from .observer import Observer

T = TypeVar("T")

class Observable(Generic[T], ABC):
    """Sujeto observable genérico tipo-seguro (thread-safe).

    Esta clase permite que múltiples observadores se suscriban y reciban notificaciones
    de eventos publicados. Es segura para uso concurrente mediante un lock.

    Attributes:
        _observadores (List[Observer[T]]): Lista de observadores suscritos.
        _lock (Lock): Mutex para operaciones thread-safe.
    """
    def __init__(self) -> None:
        """Inicializa el Observable con lista vacía de observadores y un lock."""
        self._observadores: List[Observer[T]] = []
        self._lock = Lock()

    def agregar_observador(self, observador: Observer[T]) -> None:
        """Agrega un observador a la lista si no estaba suscrito.

        Args:
            observador (Observer[T]): Instancia que será notificada de eventos.
        """
        with self._lock:
            if observador not in self._observadores:
                self._observadores.append(observador)

    def eliminar_observador(self, observador: Observer[T]) -> None:
        """Elimina un observador de la lista si estaba suscrito.

        Args:
            observador (Observer[T]): Instancia a eliminar.
        """
        with self._lock:
            if observador in self._observadores:
                self._observadores.remove(observador)

    def notificar_observadores(self, evento: T) -> None:
        """Notifica a todos los observadores suscritos sobre un evento.

        Se realiza una copia defensiva de la lista para evitar errores si la lista
        se modifica durante la notificación.

        Args:
            evento (T): Evento o dato que se quiere comunicar a los observadores.
        """
        with self._lock:
            snapshot = list(self._observadores)
        for obs in snapshot:
            obs.actualizar(evento)