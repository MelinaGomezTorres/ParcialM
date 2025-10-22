from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar("T")

class Observer(Generic[T], ABC):
    """Interfaz genérica para un Observer (observador) tipo-seguro.

    Los observadores implementan esta interfaz para recibir notificaciones de eventos
    publicados por un Observable. La tipificación genérica permite que los eventos sean
    de un tipo específico y conocido.
    """
    @abstractmethod
    def actualizar(self, evento: T) -> None:
        """Recibe la notificación de un evento publicado por un Observable.

        Este método debe ser implementado por las subclases concretas.

        Args:
            evento (T): Evento o dato publicado por el Observable.
        """
        raise NotImplementedError