class Herramienta:
    """
    Representa una herramienta utilizada en el sistema de forestación.

    Atributos:
        _id (int): Identificador único de la herramienta.
        _nombre (str): Nombre de la herramienta.
        _certificado_hys (bool): Indica si la herramienta cuenta con certificado de higiene y seguridad.
    """
    def __init__(self, id_herramienta: int, nombre: str, certificado_hys: bool):
        """
        Inicializa una herramienta con sus atributos básicos.

        Args:
            id_herramienta (int): Identificador único de la herramienta.
            nombre (str): Nombre de la herramienta.
            certificado_hys (bool): True si cuenta con certificado de higiene y seguridad.
        """
        self._id = id_herramienta
        self._nombre = nombre
        self._certificado_hys = certificado_hys

    def get_id(self) -> int:
        """Devuelve el identificador de la herramienta."""
        return self._id

    def get_nombre(self) -> str:
        """Devuelve el nombre de la herramienta."""
        return self._nombre

    def tiene_certificado_hys(self) -> bool:
        """Indica si la herramienta cuenta con certificado de higiene y seguridad."""
        return self._certificado_hys