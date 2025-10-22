from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class TierraService:
    """
    Servicio para crear instancias de Tierra junto con su Plantación asociada.

    Funcionalidad principal:
        - crear_tierra_con_plantacion(): crea la tierra y su plantación inicializada
    """
    def crear_tierra_con_plantacion(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str,
        nombre_plantacion: str,
    ) -> "Tierra":
        """
    Crea una Tierra y su Plantación asociada.

    Comportamiento:
        - Verifica que la superficie sea mayor a cero.
        - Inicializa una Plantación con:
            * nombre
            * superficie igual a la de la tierra
            * agua inicial definida por AGUA_INICIAL_PLANTACION
        - Devuelve la Tierra con la Plantación asociada.

    Args:
        id_padron_catastral (int): Identificador único catastral de la tierra.
        superficie (float): Superficie total de la tierra (m²), debe ser > 0.
        domicilio (str): Dirección de la tierra.
        nombre_plantacion (str): Nombre de la plantación a asociar.

    Returns:
        Tierra: Instancia de Tierra con su Plantación inicializada.

    Raises:
        ValueError: Si la superficie es menor o igual a cero.
    """
        from python_forestacion.entidades.terrenos.tierra import Tierra
        from python_forestacion.entidades.terrenos.plantacion import Plantacion
        from python_forestacion.constantes import AGUA_INICIAL_PLANTACION

        if superficie <= 0:
            raise ValueError("superficie debe ser mayor a cero")

        plantacion = Plantacion(
            nombre=nombre_plantacion,
            superficie=superficie,
            agua=int(AGUA_INICIAL_PLANTACION),
        )
        return Tierra(
            id_padron_catastral=id_padron_catastral,
            superficie=superficie,
            domicilio=domicilio,
            finca=plantacion,
        )