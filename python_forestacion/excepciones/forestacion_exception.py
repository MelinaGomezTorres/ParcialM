from __future__ import annotations
from typing import Optional


class ForestacionException(Exception):
    """
    Excepción base del dominio Forestación.

    Atributos:
        _user_message (str): Mensaje legible para el usuario.
        _technical_message (str): Mensaje técnico para desarrolladores/logs.
    """

    def __init__(
        self,
        user_message: str,
        technical_message: Optional[str] = None,
    ) -> None:
        super().__init__(technical_message or user_message)
        self._user_message = user_message
        self._technical_message = technical_message or user_message

    def get_user_message(self) -> str:
        """Devuelve el mensaje para mostrar al usuario."""
        return self._user_message

    def get_technical_message(self) -> str:
        """Devuelve el mensaje técnico para logs o debugging."""
        return self._technical_message

    def get_full_message(self) -> str:
        """Devuelve una combinación de mensaje de usuario y técnico."""
        return f"{self._user_message} | {self._technical_message}"