from __future__ import annotations

import os
import pickle
from typing import Optional

from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.constantes import DIRECTORIO_DATA, EXTENSION_DATA
from python_forestacion.excepciones.persistencia_exception import PersistenciaException, TipoOperacion
from python_forestacion.excepciones.mensajes_exception import MSG_ARCHIVO_NO_ENCONTRADO


class RegistroForestalService:
    """Servicio para persistir y recuperar Registros Forestales.
    Funcionalidades principales:
        - persistir(): guardar en disco usando Pickle
        - leer_registro(): recuperar desde disco
        - mostrar_datos(): imprimir información legible del registro
    """

    def persistir(self, registro: RegistroForestal) -> None:
        """Guarda el registro en disco usando Pickle.
        Comportamiento:
        - Crea el directorio de datos si no existe.
        - Genera el nombre de archivo según propietario + extensión.
        - Serializa y guarda el objeto RegistroForestal.
        - Imprime confirmación de persistencia.

        Args:
        registro (RegistroForestal): Registro a persistir.

        Raises:
        PersistenciaException: Si ocurre un error durante la escritura.
        """
        try:
            if not os.path.exists(DIRECTORIO_DATA):
                os.makedirs(DIRECTORIO_DATA)

            archivo = os.path.join(DIRECTORIO_DATA, f"{registro.get_propietario()}{EXTENSION_DATA}")
            with open(archivo, "wb") as f:
                pickle.dump(registro, f)
            print(f"Registro de {registro.get_propietario()} persistido exitosamente en {archivo}")

        except Exception as e:
            raise PersistenciaException(archivo, TipoOperacion.ESCRITURA, str(e))


    @staticmethod
    def leer_registro(nombre_propietario: str) -> RegistroForestal:
        """
    Recupera un RegistroForestal desde disco.

    Comportamiento:
        - Construye la ruta del archivo según propietario + extensión.
        - Lanza excepción si el archivo no existe.
        - Deserializa el objeto usando Pickle.
        - Imprime confirmación de recuperación.

    Args:
        nombre_propietario (str): Nombre del propietario cuyo registro se desea recuperar.

    Returns:
        RegistroForestal: Registro cargado desde disco.

    Raises:
        PersistenciaException: Si el archivo no existe o hay error al leer.
    """
        archivo = os.path.join(DIRECTORIO_DATA, f"{nombre_propietario}{EXTENSION_DATA}")

        if not os.path.exists(archivo):
            raise PersistenciaException(archivo, TipoOperacion.LECTURA, MSG_ARCHIVO_NO_ENCONTRADO)

        try:
            with open(archivo, "rb") as f:
                registro = pickle.load(f)
            print(f"Registro de {nombre_propietario} recuperado exitosamente desde {archivo}")
            return registro
        except Exception as e:
            raise PersistenciaException(archivo, TipoOperacion.LECTURA, str(e))


    def mostrar_datos(self, registro: RegistroForestal) -> None:
        """Imprime el contenido del registro en formato legible.
        Args:
        registro (RegistroForestal): Registro a mostrar.
        """
        print("\nREGISTRO FORESTAL")
        print("=================")
        print(f"Padron:      {registro.get_id_padron()}")
        print(f"Propietario: {registro.get_propietario()}")
        print(f"Avaluo:      {registro.get_avaluo()}")
        print(f"Domicilio:   {registro.get_tierra().get_domicilio()}")
        print(f"Superficie:  {registro.get_tierra().get_superficie()}")

        plantacion = registro.get_plantacion()
        print(f"Cantidad de cultivos plantados: {len(plantacion.get_cultivos())}")
        print("Listado de Cultivos plantados")
        print("____________________________\n")

        for cultivo in plantacion.get_cultivos():
            tipo = type(cultivo).__name__
            print(f"Cultivo: {tipo}")
            print(f"Superficie: {cultivo.get_superficie()} m²")
            print(f"Agua almacenada: {cultivo.get_agua()} L\n")