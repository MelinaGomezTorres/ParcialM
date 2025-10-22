from __future__ import annotations

from datetime import date


class AptoMedico:
    """
    Representa el estado de aptitud médica de un trabajador.

    Atributos:
        _apto (bool): True si el trabajador está apto, False si no.
        _fecha_emision (date): Fecha de emisión del certificado.
        _observaciones (str | None): Comentarios adicionales sobre el apto.
    """
    def __init__(self, apto: bool, fecha_emision: date, observaciones: str | None = None):
        """
        Inicializa un certificado de aptitud médica.

        Args:
            apto (bool): Indica si el trabajador está apto.
            fecha_emision (date): Fecha de emisión del certificado.
            observaciones (str | None, opcional): Comentarios adicionales.
        """
        self._apto = apto
        self._fecha_emision = fecha_emision
        self._observaciones = observaciones

    def esta_apto(self) -> bool:
        """Devuelve True si el trabajador está apto, False si no."""
        return self._apto

    def get_fecha_emision(self) -> date:
        """Devuelve la fecha de emisión del certificado."""
        return self._fecha_emision

    def get_observaciones(self) -> str | None:
        """Devuelve las observaciones del certificado, si existen."""
        return self._observaciones