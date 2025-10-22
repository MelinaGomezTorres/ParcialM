"""
INTEGRADOR FINAL - CONSOLIDACION COMPLETA DEL PROYECTO
============================================================================
Directorio raiz: /home/melina/ParcialMendoza/python_forestacion
Fecha de generacion: 2025-10-22 08:23:18
Total de archivos integrados: 67
Total de directorios procesados: 21
============================================================================
"""

# ==============================================================================
# TABLA DE CONTENIDOS
# ==============================================================================

# DIRECTORIO: .
#   1. _init_.py
#   2. constantes.py
#   3. main.py
#
# DIRECTORIO: entidades
#   4. _init_.py
#
# DIRECTORIO: entidades/cultivos
#   5. _init_.py
#   6. arbol.py
#   7. cultivo.py
#   8. hortaliza.py
#   9. lechuga.py
#   10. olivo.py
#   11. pino.py
#   12. tipo_aceituna.py
#   13. zanahoria.py
#
# DIRECTORIO: entidades/personal
#   14. _init_.py
#   15. apto_medico.py
#   16. herramienta.py
#   17. tarea.py
#   18. trabajador.py
#
# DIRECTORIO: entidades/terrenos
#   19. _init_.py
#   20. plantacion.py
#   21. registro_forestal.py
#   22. tierra.py
#
# DIRECTORIO: excepciones
#   23. _init_.py
#   24. agua_agotada_exception.py
#   25. forestacion_exception.py
#   26. mensajes_exception.py
#   27. persistencia_exception.py
#   28. superficie_insuficiente_exception.py
#
# DIRECTORIO: patrones
#   29. _init_.py
#
# DIRECTORIO: patrones/factory
#   30. _init_.py
#   31. cultivo_factory.py
#
# DIRECTORIO: patrones/observer
#   32. _init_.py
#   33. observable.py
#   34. observer.py
#
# DIRECTORIO: patrones/observer/eventos
#   35. __init__.py
#   36. evento_plantacion.py
#   37. evento_sensor.py
#
# DIRECTORIO: patrones/singleton
#   38. _init_.py
#
# DIRECTORIO: patrones/strategy
#   39. _init_.py
#   40. absorcion_agua_strategy.py
#
# DIRECTORIO: patrones/strategy/impl
#   41. __init__.py
#   42. absorcion_constante_strategy.py
#   43. absorcion_seasonal_strategy.py
#
# DIRECTORIO: riego
#   44. _init_.py
#
# DIRECTORIO: riego/control
#   45. _init_.py
#   46. control_riego_task.py
#
# DIRECTORIO: riego/sensores
#   47. _init_.py
#   48. humedad_reader_task.py
#   49. temperatura_reader_task.py
#
# DIRECTORIO: servicios
#   50. _init_.py
#
# DIRECTORIO: servicios/cultivos
#   51. _init_.py
#   52. arbol_service.py
#   53. cultivo_service.py
#   54. cultivo_service_registry.py
#   55. lechuga_service.py
#   56. olivo_service.py
#   57. pino_service.py
#   58. zanahoria_service.py
#
# DIRECTORIO: servicios/negocio
#   59. _init_.py
#   60. fincas_service.py
#   61. paquete.py
#
# DIRECTORIO: servicios/personal
#   62. _init_.py
#   63. trabajador_service.py
#
# DIRECTORIO: servicios/terrenos
#   64. _init_.py
#   65. plantacion_service.py
#   66. registro_forestal_service.py
#   67. tierra_service.py
#



################################################################################
# DIRECTORIO: .
################################################################################

# ==============================================================================
# ARCHIVO 1/67: _init_.py
# Directorio: .
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/_init_.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 2/67: constantes.py
# Directorio: .
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/constantes.py
# ==============================================================================


#  Agua / riego de planta

AGUA_INICIAL_PLANTACION = 500         
AGUA_MINIMA = 10
CONSUMO_AGUA_POR_RIEGO = 10           
CONSUMO_RIEGO = CONSUMO_AGUA_POR_RIEGO  


#  Condiciones para riego automático

TEMP_MIN_RIEGO = 8                    
TEMP_MAX_RIEGO = 15                   
HUMEDAD_MAX_RIEGO = 50                
INTERVALO_CONTROL_RIEGO = 2.5         


#  Sensores

INTERVALO_SENSOR_TEMPERATURA = 2.0    
INTERVALO_SENSOR_HUMEDAD = 3.0        
SENSOR_TEMP_MIN = -25                 
SENSOR_TEMP_MAX = 50                 
SENSOR_HUMEDAD_MIN = 0                
SENSOR_HUMEDAD_MAX = 100              


#  Threads

THREAD_JOIN_TIMEOUT = 2.0             


#  Cultivos - Constantes

# Pino
SUPERFICIE_PINO = 2.0                 
AGUA_INICIAL_PINO = 2                 
ALTURA_INICIAL_ARBOL = 1.0            
CRECIMIENTO_PINO_POR_RIEGO = 0.10     

# Olivo
SUPERFICIE_OLIVO = 3.0                
AGUA_INICIAL_OLIVO = 5                
ALTURA_INICIAL_OLIVO = 0.5            
CRECIMIENTO_OLIVO_POR_RIEGO = 0.01    

# Lechuga
SUPERFICIE_LECHUGA = 0.10             
AGUA_INICIAL_LECHUGA = 1              

# Zanahoria
SUPERFICIE_ZANAHORIA = 0.15           
AGUA_INICIAL_ZANAHORIA = 0            


#  Strategy: Absorción Estacional/Constante

MES_INICIO_VERANO = 3                 
MES_FIN_VERANO = 8                    
ABSORCION_SEASONAL_VERANO = 5         
ABSORCION_SEASONAL_INVIERNO = 2       

ABSORCION_LECHUGA = 1                 
ABSORCION_ZANAHORIA = 2              

ABSORCION_CONST_LECHUGA = 1          
ABSORCION_CONST_ZANAHORIA = 2        

# Demo / Debug 
DEBUG_RIEGO = True          
PROB_TEMP_EN_RANGO = 0.35   
PROB_HUM_BAJA = 0.35        

# Persistencia 
DIRECTORIO_DATA = "data"
EXTENSION_DATA = ".dat"

# ==============================================================================
# ARCHIVO 3/67: main.py
# Directorio: .
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/main.py
# ==============================================================================

from __future__ import annotations

import time
from datetime import date

from python_forestacion.constantes import THREAD_JOIN_TIMEOUT

from python_forestacion.servicios.terrenos.tierra_service import TierraService
from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.servicios.terrenos.registro_forestal_service import (
    RegistroForestalService,
)

from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService

from python_forestacion.riego.sensores.temperatura_reader_task import (
    TemperaturaReaderTask,
)
from python_forestacion.riego.sensores.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.control.control_riego_task import ControlRiegoTask

from python_forestacion.entidades.personal.tarea import Tarea
from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.personal.herramienta import Herramienta
from python_forestacion.servicios.personal.trabajador_service import TrabajadorService

from python_forestacion.servicios.negocio.fincas_service import FincasService
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.pino import Pino


def banner(t: str) -> None:
    print("\n" + "-" * 70)
    print(f"  {t}")
    print("-" * 70)


def main() -> None:
    print("=" * 70)
    print("         SISTEMA DE GESTION FORESTAL - PATRONES DE DISEÑO")
    print("=" * 70)


    banner("PATRON SINGLETON: Inicializando servicios")
    ps = PlantacionService()
    print("[OK] PlantacionService inicializado y Registry cargado")

    banner("1) CREAR TIERRA + PLANTACION")
    ts = TierraService()
    tierra = ts.crear_tierra_con_plantacion(
        id_padron_catastral=1,
        superficie=10000.0,
        domicilio="Agrelo, Mendoza",
        nombre_plantacion="Finca del Madero",
    )
    plantacion = tierra.get_finca()
    print("[OK] Tierra y plantación creadas")


    banner("2) FACTORY: PLANTAR CULTIVOS (Pino/Lechuga/Olivo/Zanahoria)")
    ps.plantar(plantacion, "Pino", 2)
    ps.plantar(plantacion, "Lechuga", 3)
    ps.plantar(plantacion, "Olivo", 1)
    ps.plantar(plantacion, "Zanahoria", 1)


    banner("3) STRATEGY: REGAR MANUALMENTE (2 veces)")
    agua_antes = plantacion.get_agua_disponible()
    print(f"Agua antes: {agua_antes} L")
    ps.regar(plantacion)
    ps.regar(plantacion)
    agua_despues = plantacion.get_agua_disponible()
    print(f"Agua después: {agua_despues} L")


    banner("4) OBSERVER: RIEGO AUTOMATIZADO (sensores + control)")
    tarea_temp = TemperaturaReaderTask()
    tarea_hum = HumedadReaderTask()
    tarea_ctrl = ControlRiegoTask(tarea_temp, tarea_hum, plantacion, ps)

    tarea_temp.start()
    tarea_hum.start()
    tarea_ctrl.start()

    time.sleep(6)

    tarea_temp.detener()
    tarea_hum.detener()
    tarea_ctrl.detener()
    tarea_temp.join(timeout=THREAD_JOIN_TIMEOUT)
    tarea_hum.join(timeout=THREAD_JOIN_TIMEOUT)
    tarea_ctrl.join(timeout=THREAD_JOIN_TIMEOUT)
    print("[OK] Riego automático detenido limpiamente")


    banner("5) PERSISTENCIA: Guardar y leer RegistroForestal")
    registro = RegistroForestal(
        id_padron=1,
        tierra=tierra,
        plantacion=plantacion,
        propietario="Juan Perez",
        avaluo=50309233.55,
    )
    rfs = RegistroForestalService()
    rfs.persistir(registro)
    registro_leido = RegistroForestalService.leer_registro("Juan Perez")
    rfs.mostrar_datos(registro_leido)


    banner("5bis) GESTION DE PERSONAL: Apto médico y trabajo")
    trabajador_service = TrabajadorService()
    tareas = [
        Tarea(1, date.today(), "Desmalezar"),
        Tarea(2, date.today(), "Abonar"),
        Tarea(3, date.today(), "Marcar surcos"),
    ]
    trabajador = Trabajador(dni=43888734, nombre="Juan Perez", tareas=tareas)
    trabajador_service.asignar_apto_medico(
        trabajador=trabajador,
        apto=True,
        fecha_emision=date.today(),
        observaciones="Apto OK",
    )
    herramienta = Herramienta(id_herramienta=1, nombre="Pala", certificado_hys=True)
    trabajo_ok = trabajador_service.trabajar(trabajador, date.today(), herramienta)
    print(f"[OK] Apto: {trabajador.get_apto_medico().esta_apto()}  |  Trabajó: {trabajo_ok}")


    banner("6) COSECHA Y EMPAQUETADO TIPADO (por tipo)")
    fincas = FincasService()
    fincas.add_finca(registro)
    caja_lechugas = fincas.cosechar_yempaquetar(Lechuga)
    caja_lechugas.mostrar_contenido_caja()
    caja_pinos = fincas.cosechar_yempaquetar(Pino)
    caja_pinos.mostrar_contenido_caja()

    print("\n" + "=" * 70)
    print("              EJEMPLO COMPLETADO EXITOSAMENTE")
    print("=" * 70)
    print("  [OK] SINGLETON   - CultivoServiceRegistry (instancia única)")
    print("  [OK] FACTORY     - Creación de cultivos (4 especies)")
    print("  [OK] OBSERVER    - Sensores y controlador de riego")
    print("  [OK] STRATEGY    - Absorción de agua diferenciada")
    print("  [OK] PERSONAL    - Apto médico + ejecución de tareas")
    print("  [OK] COSECHA     - Empaquetado tipado")
    print("  [OK] PERSISTENCIA- Guardar y leer registro")
    print("=" * 70)


if __name__ == "__main__":
    main()


"""
main.py - Sistema de Gestión Forestal

Este script es el punto de entrada de la aplicación de gestión forestal.
Permite interactuar con las funcionalidades principales de la plataforma,
incluyendo la creación de tierras y plantaciones, plantado de cultivos,
riego manual y automático, gestión de personal, persistencia de registros
y cosecha tipada de cultivos.

Se demuestran los siguientes patrones de diseño:
    - SINGLETON: PlantacionService con CultivoServiceRegistry.
    - FACTORY: Creación de cultivos (Pino, Lechuga, Olivo, Zanahoria).
    - STRATEGY: Absorción de agua diferenciada según tipo de cultivo.
    - OBSERVER: Riego automático mediante sensores y controlador.
    - PERSISTENCIA: Guardado y lectura de RegistroForestal.
    - PERSONAL: Gestión de apto médico y ejecución de tareas.
    - COSECHA: Empaquetado tipado por tipo de cultivo.

El flujo del main.py incluye:
1. Inicialización de servicios.
2. Creación de Tierra y Plantación.
3. Plantado de cultivos mediante Factory.
4. Riego manual y automático.
5. Persistencia de registros.
6. Gestión de personal y ejecución de tareas.
7. Cosecha y empaquetado tipado.
8. Impresión de resultados de todas las etapas.

Este archivo sirve como ejemplo de integración de todas las capas de la aplicación
y puede ejecutarse directamente para observar el funcionamiento completo del sistema.
"""



################################################################################
# DIRECTORIO: entidades
################################################################################

# ==============================================================================
# ARCHIVO 4/67: _init_.py
# Directorio: entidades
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/_init_.py
# ==============================================================================




################################################################################
# DIRECTORIO: entidades/cultivos
################################################################################

# ==============================================================================
# ARCHIVO 5/67: _init_.py
# Directorio: entidades/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/_init_.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 6/67: arbol.py
# Directorio: entidades/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/arbol.py
# ==============================================================================

from __future__ import annotations
from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Arbol(Cultivo):
    """
    Clase base que representa un árbol dentro del sistema de forestación.

    Hereda de:
        Cultivo: clase base para todos los tipos de cultivos.

    Atributos:
        _id_seq (int): contador interno para asignar IDs únicos.
        _id (int): identificador único del árbol.
        _altura (float): altura actual del árbol en metros.
    """

    _id_seq: int = 0

    @classmethod
    def _next_id(cls) -> int:
        cls._id_seq += 1
        return cls._id_seq
    
        """
        Genera el próximo ID único para un árbol.

        Returns:
            int: nuevo ID secuencial.
        """

    def __init__(self, agua: int, superficie: float, altura_inicial: float) -> None:
        super().__init__(agua=agua, superficie=superficie)
        if altura_inicial < 0:
            raise ValueError("altura debe ser >= 0")
        self._id = self._next_id()
        self._altura = float(altura_inicial)

        """
        Inicializa un objeto Arbol.

        Args:
            agua (int): cantidad de agua necesaria para el cultivo.
            superficie (float): superficie ocupada en m².
            altura_inicial (float): altura inicial del árbol en metros.

        Raises:
            ValueError: si la altura inicial es negativa.
        """

     
    def get_id(self) -> int:
        return int(self._id)
    """
        Devuelve el identificador único del árbol.

        Returns:
            int: ID del árbol.
    """

    def get_altura(self) -> float:
        return float(self._altura)
        """
        Devuelve la altura actual del árbol.

        Returns:
            float: altura en metros.
        """

    def set_altura(self, altura: float) -> None:
        if altura < 0:
            raise ValueError("altura debe ser >= 0")
        self._altura = float(altura)

        """
        Establece una nueva altura para el árbol.

        Args:
            altura (float): nueva altura en metros.

        Raises:
            ValueError: si la altura es negativa.
        """

# ==============================================================================
# ARCHIVO 7/67: cultivo.py
# Directorio: entidades/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/cultivo.py
# ==============================================================================

from __future__ import annotations
from abc import ABC, abstractmethod


class Cultivo(ABC):
    """
    Clase base abstracta para todos los cultivos del sistema.

    Contiene los datos comunes a cualquier tipo de cultivo, como la cantidad
    de agua utilizada y la superficie ocupada.

    Atributos:
        _agua (int): cantidad de agua en litros.
        _superficie (float): superficie ocupada en metros cuadrados.
    """

    def __init__(self, agua: int, superficie: float) -> None:
        """
        Inicializa un nuevo cultivo con sus valores de agua y superficie.

        Args:
            agua (int): cantidad de agua utilizada en litros.
            superficie (float): superficie ocupada en metros cuadrados.

        Raises:
            ValueError: si el agua es negativa o la superficie no es mayor a cero.
        """
        if agua < 0:
            raise ValueError("agua no puede ser negativa")
        if superficie <= 0:
            raise ValueError("superficie debe ser mayor a cero")
        self._agua = int(agua)
        self._superficie = float(superficie)

    def get_agua(self) -> int:
        """
        Devuelve la cantidad de agua utilizada por el cultivo.

        Returns:
            int: cantidad de agua en litros.
        """
        return int(self._agua)

    def set_agua(self, litros: int) -> None:
        """
        Establece una nueva cantidad de agua utilizada por el cultivo.

        Args:
            litros (int): nueva cantidad de agua en litros.

        Raises:
            ValueError: si el valor es negativo.
        """
        if litros < 0:
            raise ValueError("agua no puede ser negativa")
        self._agua = int(litros)

    def get_superficie(self) -> float:
        """
        Devuelve la superficie ocupada por el cultivo.

        Returns:
            float: superficie en metros cuadrados.
        """
        return float(self._superficie)

# ==============================================================================
# ARCHIVO 8/67: hortaliza.py
# Directorio: entidades/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/hortaliza.py
# ==============================================================================

from __future__ import annotations
from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Hortaliza(Cultivo):
    """
    Clase base que representa una hortaliza dentro del sistema de forestación.

    Hereda de:
        Cultivo: clase base con los atributos comunes (agua y superficie).

    Atributos:
        _invernadero (bool): indica si la hortaliza se cultiva en invernadero.
    """

    def __init__(self, agua: int, superficie: float, invernadero: bool) -> None:
        """
        Inicializa una nueva instancia de Hortaliza.

        Args:
            agua (int): cantidad de agua utilizada en litros.
            superficie (float): superficie ocupada en metros cuadrados.
            invernadero (bool): True si se cultiva en invernadero, False en campo abierto.
        """
        super().__init__(agua=agua, superficie=superficie)
        self._invernadero = bool(invernadero)

    def is_invernadero(self) -> bool:
        """
        Indica si la hortaliza se cultiva en invernadero.

        Returns:
            bool: True si es de invernadero, False si es de campo abierto.
        """
        return bool(self._invernadero)

    def set_invernadero(self, valor: bool) -> None:
        """
        Define si la hortaliza se cultiva en invernadero.

        Args:
            valor (bool): True para invernadero, False para campo abierto.
        """
        self._invernadero = bool(valor)

# ==============================================================================
# ARCHIVO 9/67: lechuga.py
# Directorio: entidades/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/lechuga.py
# ==============================================================================

from __future__ import annotations
from python_forestacion.constantes import (
    AGUA_INICIAL_LECHUGA,
    SUPERFICIE_LECHUGA,
)
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza


class Lechuga(Hortaliza):
    """
    Clase que representa una hortaliza específica: Lechuga.

    Hereda de:
        Hortaliza: incluye atributos comunes de hortalizas, como agua, superficie e invernadero.

    Atributos:
        _variedad (str): variedad de la lechuga.
    """

    def __init__(self, variedad: str) -> None:
        """
        Inicializa una nueva instancia de Lechuga con parámetros por defecto.

        Args:
            variedad (str): nombre de la variedad. Si no se proporciona, se usa 'Crespa'.
        """
        super().__init__(
            agua=int(AGUA_INICIAL_LECHUGA),
            superficie=float(SUPERFICIE_LECHUGA),
            invernadero=True,
        )
        self._variedad = str(variedad or "Crespa")

    def get_variedad(self) -> str:
        """
        Obtiene la variedad de la lechuga.

        Returns:
            str: nombre de la variedad.
        """
        return str(self._variedad)

    def set_variedad(self, variedad: str) -> None:
        """
        Define la variedad de la lechuga.

        Args:
            variedad (str): nombre de la variedad a asignar.
        """
        self._variedad = str(variedad)

# ==============================================================================
# ARCHIVO 10/67: olivo.py
# Directorio: entidades/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/olivo.py
# ==============================================================================

from __future__ import annotations
from python_forestacion.constantes import (
    AGUA_INICIAL_OLIVO,
    SUPERFICIE_OLIVO,
)
from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna


class Olivo(Arbol):
    """
    Clase que representa un árbol de tipo Olivo.

    Hereda de:
        Arbol: incluye atributos comunes de árboles como id, altura, agua y superficie.

    Atributos:
        _tipo_aceituna (TipoAceituna): tipo de aceituna que produce el olivo.
    """

    def __init__(self, tipo_aceituna: TipoAceituna) -> None:
        """
        Inicializa un nuevo Olivo con parámetros por defecto y un tipo de aceituna.

        Args:
            tipo_aceituna (TipoAceituna): tipo de aceituna que produce el árbol.
        """
        super().__init__(
            agua=int(AGUA_INICIAL_OLIVO),
            superficie=float(SUPERFICIE_OLIVO),
            altura_inicial=0.5,
        )
        self._tipo_aceituna = tipo_aceituna

    def get_tipo_aceituna(self) -> TipoAceituna:
        """
        Obtiene el tipo de aceituna del olivo.

        Returns:
            TipoAceituna: tipo de aceituna asignado al árbol.
        """
        return self._tipo_aceituna

    def set_tipo_aceituna(self, tipo: TipoAceituna) -> None:
        """
        Define el tipo de aceituna del olivo.

        Args:
            tipo (TipoAceituna): nuevo tipo de aceituna a asignar.
        """
        self._tipo_aceituna = tipo

# ==============================================================================
# ARCHIVO 11/67: pino.py
# Directorio: entidades/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/pino.py
# ==============================================================================

from __future__ import annotations
from python_forestacion.constantes import (
    AGUA_INICIAL_PINO,
    SUPERFICIE_PINO,
    ALTURA_INICIAL_ARBOL,
)
from python_forestacion.entidades.cultivos.arbol import Arbol


class Pino(Arbol):
    """
    Clase que representa un árbol de tipo Pino.

    Hereda de:
        Arbol: incluye atributos comunes de árboles como id, altura, agua y superficie.

    Atributos:
        _variedad (str): variedad específica del pino.
    """

    def __init__(self, variedad: str) -> None:
        """
        Inicializa un nuevo Pino con parámetros por defecto y una variedad específica.

        Args:
            variedad (str): nombre de la variedad del pino. Por defecto "Parana" si no se proporciona.
        """
        super().__init__(
            agua=int(AGUA_INICIAL_PINO),
            superficie=float(SUPERFICIE_PINO),
            altura_inicial=float(ALTURA_INICIAL_ARBOL),
        )
        self._variedad = str(variedad or "Parana")

    def get_variedad(self) -> str:
        """
        Obtiene la variedad del pino.

        Returns:
            str: variedad asignada al árbol.
        """
        return str(self._variedad)

    def set_variedad(self, variedad: str) -> None:
        """
        Define la variedad del pino.

        Args:
            variedad (str): nueva variedad a asignar al árbol.
        """
        self._variedad = str(variedad)

# ==============================================================================
# ARCHIVO 12/67: tipo_aceituna.py
# Directorio: entidades/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/tipo_aceituna.py
# ==============================================================================

from __future__ import annotations
from enum import Enum


class TipoAceituna(Enum):
    """
    Enumeración que representa los tipos de aceituna disponibles para un Olivo.

    Valores:
        ARBEQUINA: variedad Arbequina
        PICUAL: variedad Picual
        MANZANILLA: variedad Manzanilla
    """
    ARBEQUINA = "Arbequina"
    PICUAL = "Picual"
    MANZANILLA = "Manzanilla"

# ==============================================================================
# ARCHIVO 13/67: zanahoria.py
# Directorio: entidades/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/cultivos/zanahoria.py
# ==============================================================================

from __future__ import annotations
from python_forestacion.constantes import (
    AGUA_INICIAL_ZANAHORIA,
    SUPERFICIE_ZANAHORIA,
)
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza


class Zanahoria(Hortaliza):
    """
    Hortaliza Zanahoria.

    Atributos:
        _baby_carrot (bool): Indica si es tipo "baby carrot".
    """

    def __init__(self, baby_carrot: bool) -> None:
        """
        Inicializa una Zanahoria con valores de agua, superficie e invernadero.

        Args:
            baby_carrot (bool): True si es baby carrot, False si no.
        """
        super().__init__(
            agua=int(AGUA_INICIAL_ZANAHORIA),
            superficie=float(SUPERFICIE_ZANAHORIA),
            invernadero=False,
        )
        self._baby_carrot = bool(baby_carrot)

    def is_baby_carrot(self) -> bool:
        """Devuelve True si es baby carrot, False si no."""
        return bool(self._baby_carrot)

    def set_baby_carrot(self, valor: bool) -> None:
        """Establece si la zanahoria es baby carrot."""
        self._baby_carrot = bool(valor)


################################################################################
# DIRECTORIO: entidades/personal
################################################################################

# ==============================================================================
# ARCHIVO 14/67: _init_.py
# Directorio: entidades/personal
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/personal/_init_.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 15/67: apto_medico.py
# Directorio: entidades/personal
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/personal/apto_medico.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 16/67: herramienta.py
# Directorio: entidades/personal
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/personal/herramienta.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 17/67: tarea.py
# Directorio: entidades/personal
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/personal/tarea.py
# ==============================================================================

from __future__ import annotations

from datetime import date


class Tarea:
    """
    Representa una tarea programada para un trabajador o proceso.

    Atributos:
        _id (int): Identificador único de la tarea.
        _fecha_programada (date): Fecha en que debe realizarse la tarea.
        _descripcion (str): Descripción de la tarea.
        _completada (bool): Indica si la tarea fue completada.
    """

    def __init__(self, id_tarea: int, fecha_programada: date, descripcion: str):
        """
        Inicializa una tarea con sus atributos principales.

        Args:
            id_tarea (int): Identificador único de la tarea.
            fecha_programada (date): Fecha programada de ejecución.
            descripcion (str): Descripción breve de la tarea.
        """
        self._id = id_tarea
        self._fecha_programada = fecha_programada
        self._descripcion = descripcion
        self._completada = False

    def get_id(self) -> int:
        """Devuelve el identificador de la tarea."""
        return self._id

    def get_fecha_programada(self) -> date:
        """Devuelve la fecha programada de la tarea."""
        return self._fecha_programada

    def get_descripcion(self) -> str:
        """Devuelve la descripción de la tarea."""
        return self._descripcion

    def esta_completada(self) -> bool:
        """Indica si la tarea ya fue completada."""
        return self._completada

    def marcar_completada(self) -> None:
        """Marca la tarea como completada."""
        self._completada = True

# ==============================================================================
# ARCHIVO 18/67: trabajador.py
# Directorio: entidades/personal
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/personal/trabajador.py
# ==============================================================================

from __future__ import annotations

from typing import List, Optional

from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.tarea import Tarea


class Trabajador:
    """
    Representa un trabajador del sistema de gestión forestal.

    Atributos:
        _dni (int): Documento nacional de identidad.
        _nombre (str): Nombre del trabajador.
        _tareas (List[Tarea]): Lista de tareas asignadas.
        _apto_medico (Optional[AptoMedico]): Certificado médico del trabajador.
    """
    def __init__(self, dni: int, nombre: str, tareas: List[Tarea] | None = None, apto_medico: Optional[AptoMedico] = None):
        """
        Inicializa un trabajador con sus datos y tareas opcionales.

        Args:
            dni (int): DNI del trabajador.
            nombre (str): Nombre completo del trabajador.
            tareas (List[Tarea] | None): Lista inicial de tareas (opcional).
            apto_medico (Optional[AptoMedico]): Certificado médico (opcional).
        """
        self._dni = dni
        self._nombre = nombre
        self._tareas: List[Tarea] = list(tareas) if tareas else []
        self._apto_medico = apto_medico

    def get_dni(self) -> int:
        """Devuelve el DNI del trabajador."""
        return self._dni

    def get_nombre(self) -> str:
        """Devuelve el nombre del trabajador."""
        return self._nombre

    def get_tareas(self) -> List[Tarea]:
        """
        Devuelve una copia de la lista de tareas asignadas.

        Nota:
            Se retorna una copia para evitar modificaciones externas (defensive copy).
        """
        return list(self._tareas)

    def set_tareas(self, tareas: List[Tarea]) -> None:
        """Reemplaza la lista de tareas con una nueva lista."""
        self._tareas = list(tareas)

    def get_apto_medico(self) -> Optional[AptoMedico]:
        """Devuelve el certificado médico del trabajador, si existe."""
        return self._apto_medico

    def set_apto_medico(self, apto: AptoMedico) -> None:
        """Asigna o reemplaza el certificado médico del trabajador."""
        self._apto_medico = apto


################################################################################
# DIRECTORIO: entidades/terrenos
################################################################################

# ==============================================================================
# ARCHIVO 19/67: _init_.py
# Directorio: entidades/terrenos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/terrenos/_init_.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 20/67: plantacion.py
# Directorio: entidades/terrenos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/terrenos/plantacion.py
# ==============================================================================

from __future__ import annotations


from typing import List, Type, TYPE_CHECKING


from python_forestacion.constantes import AGUA_INICIAL_PLANTACION

if TYPE_CHECKING:
    
    from python_forestacion.entidades.cultivos.cultivo import Cultivo
    from python_forestacion.entidades.personal.trabajador import Trabajador


class Plantacion:
    """
    Representa una plantación con superficie, agua, cultivos y trabajadores.

    Atributos:
        _nombre (str): Nombre identificador de la plantación.
        _superficie_total (float): Superficie total disponible en m².
        _agua_disponible (int): Litros de agua disponibles para riego.
        _cultivos (List[Cultivo]): Lista de cultivos plantados.
        _trabajadores (List[Trabajador]): Lista de trabajadores asignados.
    """


    def __init__(self, nombre: str, superficie: float, agua: int = AGUA_INICIAL_PLANTACION) -> None:
        if not nombre or not isinstance(nombre, str):
            raise ValueError("El nombre de la plantación no puede ser nulo/vacío.")
        if superficie <= 0:
            raise ValueError("La superficie de la plantación debe ser mayor a cero.")
        if agua < 0:
            raise ValueError("El agua disponible no puede ser negativa.")

        self._nombre: str = nombre
        self._superficie_total: float = float(superficie)
        self._agua_disponible: int = int(agua)
        self._cultivos: List['Cultivo'] = []
        self._trabajadores: List['Trabajador'] = []

    
    
    def get_nombre(self) -> str:
        return self._nombre
    """Devuelve el nombre de la plantación."""
    
    def set_nombre(self, nombre: str) -> None:
        """Actualiza el nombre de la plantación."""
        if not nombre:
            raise ValueError("El nombre no puede ser vacío.")
        self._nombre = nombre

   
    
    def get_superficie_total(self) -> float:
        """Devuelve la superficie total de la plantación."""
        return self._superficie_total

    def set_superficie_total(self, superficie: float) -> None:
        """Actualiza la superficie total, validando que no sea menor a la ocupada."""
        if superficie <= 0:
            raise ValueError("La superficie total debe ser > 0.")
        
        if superficie < self.get_superficie_ocupada():
            raise ValueError("La nueva superficie es menor a la ya ocupada por cultivos.")
        self._superficie_total = float(superficie)

    def get_superficie_ocupada(self) -> float:
        """Suma de la superficie de todos los cultivos."""
        return sum(c.get_superficie() for c in self._cultivos)

    def get_superficie_disponible(self) -> float:
        """Calcula la superficie disponible restante."""
        return self._superficie_total - self.get_superficie_ocupada()

 
    def get_agua_disponible(self) -> int:
        """Devuelve los litros de agua disponibles para riego."""
        return self._agua_disponible

    def set_agua_disponible(self, litros: int) -> None:
        """Actualiza el agua disponible para la plantación."""
        if litros < 0:
            raise ValueError("El agua disponible no puede ser negativa.")
        self._agua_disponible = int(litros)

   
    def get_cultivos(self) -> List['Cultivo']:
        """Devuelve una copia defensiva de la lista de cultivos."""
        return list(self._cultivos)

    def add_cultivo(self, cultivo: 'Cultivo') -> None:
        """Agrega un cultivo (no valida superficie aquí: lo hace el servicio)."""
        self._cultivos.append(cultivo)

    def add_cultivos(self, cultivos: List['Cultivo']) -> None:
        self._cultivos.extend(cultivos)
        """Agrega varios cultivos a la plantación."""

    def agregar_cultivo(self, cultivo: 'Cultivo') -> None:
        """Alias de add_cultivo."""
        self.add_cultivo(cultivo)

    def agregar_cultivos(self, cultivos: List['Cultivo']) -> None:
        """Alias de add_cultivos."""
        self.add_cultivos(cultivos)

    def remove_cultivo(self, cultivo: 'Cultivo') -> None:
        """Elimina una instancia concreta de cultivo si existe."""
        try:
            self._cultivos.remove(cultivo)
        except ValueError:
            pass  

    def remove_cultivos_por_tipo(self, tipo: Type['Cultivo']) -> List['Cultivo']:
        """Elimina todos los cultivos de un tipo y devuelve los removidos (útil para cosecha)."""
        removidos: List['Cultivo'] = [c for c in self._cultivos if isinstance(c, tipo)]
        self._cultivos = [c for c in self._cultivos if not isinstance(c, tipo)]
        return removidos


    def set_trabajadores(self, trabajadores: List['Trabajador']) -> None:
        """Reemplaza la lista de trabajadores (defensive copy)."""
        self._trabajadores = list(trabajadores)

    def get_trabajadores(self) -> List['Trabajador']:
        """Devuelve una copia defensiva de la lista de trabajadores."""
        return list(self._trabajadores)

    def __repr__(self) -> str:
        return (
            f"Plantacion(nombre={self._nombre!r}, sup_total={self._superficie_total}, "
            f"agua={self._agua_disponible}, cultivos={len(self._cultivos)}, "
            f"trabajadores={len(self._trabajadores)})"
        )

# ==============================================================================
# ARCHIVO 21/67: registro_forestal.py
# Directorio: entidades/terrenos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/terrenos/registro_forestal.py
# ==============================================================================

from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.tierra import Tierra
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class RegistroForestal:
    """
    Registro que vincula una Tierra con su Plantación, Propietario y Avalúo.

    Atributos:
        _id_padron (int): Identificador único del padrón.
        _tierra (Tierra): Referencia a la tierra registrada.
        _plantacion (Plantacion): Referencia a la plantación asociada.
        _propietario (str): Nombre del propietario.
        _avaluo (float): Avalúo económico de la propiedad.
    """
    def __init__(self, id_padron: int, tierra: "Tierra", plantacion: "Plantacion", propietario: str, avaluo: float) -> None:
        if id_padron <= 0:
            raise ValueError("id_padron debe ser > 0")
        if avaluo <= 0:
            raise ValueError("avaluo debe ser > 0")
        self._id_padron = int(id_padron)
        self._tierra = tierra
        self._plantacion = plantacion
        self._propietario = str(propietario)
        self._avaluo = float(avaluo)

    def get_id_padron(self) -> int:
        """Devuelve el identificador del padrón."""
        return int(self._id_padron)

    def get_tierra(self) -> "Tierra":
        """Devuelve la tierra asociada al registro."""
        return self._tierra

    def get_plantacion(self) -> "Plantacion":
        """Devuelve la plantación asociada al registro."""
        return self._plantacion

    def get_propietario(self) -> str:
        """Devuelve el nombre del propietario."""
        return str(self._propietario)

    def get_avaluo(self) -> float:
        """Devuelve el avalúo económico de la propiedad."""
        return float(self._avaluo)

# ==============================================================================
# ARCHIVO 22/67: tierra.py
# Directorio: entidades/terrenos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/entidades/terrenos/tierra.py
# ==============================================================================

from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class Tierra:
    """
    Representa un terreno catastral con una plantación asociada.

    Atributos:
        _id_padron_catastral (int): Identificador único catastral.
        _superficie (float): Superficie del terreno en m².
        _domicilio (str): Dirección del terreno.
        _finca (Plantacion): Plantación asociada al terreno.
    """

    def __init__(self, id_padron_catastral: int, superficie: float, domicilio: str, finca: "Plantacion") -> None:
        if id_padron_catastral <= 0:
            raise ValueError("id_padron_catastral debe ser > 0")
        if superficie <= 0:
            raise ValueError("superficie debe ser > 0")
        self._id_padron_catastral = int(id_padron_catastral)
        self._superficie = float(superficie)
        self._domicilio = str(domicilio)
        self._finca = finca

    def get_id_padron_catastral(self) -> int:
        """Devuelve el id del padrón catastral."""
        return int(self._id_padron_catastral)

    def get_superficie(self) -> float:
        """Devuelve la superficie del terreno."""
        return float(self._superficie)

    def set_superficie(self, superficie: float) -> None:
        """Actualiza la superficie del terreno."""
        if superficie <= 0:
            raise ValueError("superficie debe ser > 0")
        self._superficie = float(superficie)

    def get_domicilio(self) -> str:
        """Devuelve el domicilio del terreno."""
        return str(self._domicilio)

    def set_domicilio(self, domicilio: str) -> None:
        """Actualiza el domicilio del terreno."""
        self._domicilio = str(domicilio)

    def get_finca(self) -> "Plantacion":
        """Devuelve la plantación asociada al terreno."""
        return self._finca

    def set_finca(self, finca: "Plantacion") -> None:
        """Actualiza la plantación asociada al terreno."""
        self._finca = finca


################################################################################
# DIRECTORIO: excepciones
################################################################################

# ==============================================================================
# ARCHIVO 23/67: _init_.py
# Directorio: excepciones
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/excepciones/_init_.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 24/67: agua_agotada_exception.py
# Directorio: excepciones
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/excepciones/agua_agotada_exception.py
# ==============================================================================

from __future__ import annotations
from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MSG_AGUA_AGOTADA


class AguaAgotadaException(ForestacionException):
    """
    Excepción que se lanza cuando no hay suficiente agua para regar un cultivo.

    Atributos:
        _disponible (int): Agua disponible en litros.
        _requerido (int): Agua requerida en litros.
    """


    def __init__(self, agua_disponible: int, requerido: int) -> None:
        tech = f"Agua disponible={agua_disponible}L, Requerido={requerido}L"
        super().__init__(MSG_AGUA_AGOTADA, tech)
        self._disponible = agua_disponible
        self._requerido = requerido

    def get_agua_disponible(self) -> int:
        """Devuelve el agua disponible en litros."""
        return self._disponible

    def get_agua_requerida(self) -> int:
        """Devuelve el agua requerida en litros."""
        return self._requerido

# ==============================================================================
# ARCHIVO 25/67: forestacion_exception.py
# Directorio: excepciones
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/excepciones/forestacion_exception.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 26/67: mensajes_exception.py
# Directorio: excepciones
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/excepciones/mensajes_exception.py
# ==============================================================================

MSG_SUPERFICIE_INSUF = "Superficie insuficiente para plantar la cantidad solicitada."
"""Mensaje de error cuando la superficie disponible no alcanza para los cultivos solicitados."""

MSG_AGUA_AGOTADA = "Agua insuficiente para realizar el riego."
"""Mensaje de error cuando no hay agua suficiente para regar los cultivos."""

MSG_PERSISTENCIA_ERROR = "Ocurrió un error de persistencia de registros."
"""Mensaje de error general relacionado con fallos al guardar o leer registros."""

MSG_ARCHIVO_NO_ENCONTRADO = "Archivo de registro no encontrado."
"""Mensaje de error cuando un archivo esperado para la persistencia no se encuentra."""

MSG_PROPIETARIO_INVALIDO = "El nombre del propietario no puede ser nulo o vacío."
"""Mensaje de error cuando el nombre del propietario proporcionado es inválido (vacío o nulo)."""

# ==============================================================================
# ARCHIVO 27/67: persistencia_exception.py
# Directorio: excepciones
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/excepciones/persistencia_exception.py
# ==============================================================================

from __future__ import annotations
from enum import Enum
from typing import Optional
from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MSG_PERSISTENCIA_ERROR


class TipoOperacion(Enum):
    """Tipos de operación sobre archivos para persistencia."""
    LECTURA = "LECTURA"
    ESCRITURA = "ESCRITURA"


class PersistenciaException(ForestacionException):
    """Excepción específica para errores de persistencia de archivos.

    Se lanza cuando ocurre un fallo durante la lectura o escritura de archivos.
    
    Atributos:
        _archivo: Nombre del archivo sobre el cual ocurrió el error.
        _operacion: Tipo de operación (LECTURA o ESCRITURA) que falló.
    """
    def __init__(
        self,
        nombre_archivo: str,
        tipo_operacion: TipoOperacion,
        detalle_tecnico: Optional[str] = None,
    ) -> None:
        """Inicializa la excepción de persistencia.

        Args:
            nombre_archivo: Nombre del archivo involucrado en el error.
            tipo_operacion: Tipo de operación que falló (LECTURA o ESCRITURA).
            detalle_tecnico: Información técnica opcional sobre el error.
        """

        tech = f"{tipo_operacion.value} -> {nombre_archivo}"
        if detalle_tecnico:
            tech = f"{tech} | {detalle_tecnico}"
        super().__init__(MSG_PERSISTENCIA_ERROR, tech)
        self._archivo = nombre_archivo
        self._operacion = tipo_operacion

    def get_nombre_archivo(self) -> str:
        """Devuelve el nombre del archivo involucrado en la excepción."""
        return self._archivo

    def get_tipo_operacion(self) -> TipoOperacion:
        """Devuelve el tipo de operación que falló (LECTURA o ESCRITURA)."""

        return self._operacion

# ==============================================================================
# ARCHIVO 28/67: superficie_insuficiente_exception.py
# Directorio: excepciones
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/excepciones/superficie_insuficiente_exception.py
# ==============================================================================

from __future__ import annotations
from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MSG_SUPERFICIE_INSUF


class SuperficieInsuficienteException(ForestacionException):
    """Excepción lanzada cuando no hay suficiente superficie disponible para plantar.

    Atributos:
        _requerida: Superficie requerida para realizar la plantación (en m²).
        _disponible: Superficie actualmente disponible en la plantación (en m²).
    """

    def __init__(self, requerida: float, disponible: float) -> None:
        """Inicializa la excepción con la superficie requerida y disponible.

        Args:
            requerida: La superficie que se necesita para plantar.
            disponible: La superficie que efectivamente está disponible.
        """
        tech = f"Requerida={requerida}m2, Disponible={disponible}m2"
        super().__init__(MSG_SUPERFICIE_INSUF, tech)
        self._requerida = requerida
        self._disponible = disponible

    def get_superficie_requerida(self) -> float:
        """Devuelve la superficie requerida para la plantación."""
        return self._requerida

    def get_superficie_disponible(self) -> float:
        """Devuelve la superficie actualmente disponible."""
        return self._disponible


################################################################################
# DIRECTORIO: patrones
################################################################################

# ==============================================================================
# ARCHIVO 29/67: _init_.py
# Directorio: patrones
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/_init_.py
# ==============================================================================




################################################################################
# DIRECTORIO: patrones/factory
################################################################################

# ==============================================================================
# ARCHIVO 30/67: _init_.py
# Directorio: patrones/factory
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/factory/_init_.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 31/67: cultivo_factory.py
# Directorio: patrones/factory
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/factory/cultivo_factory.py
# ==============================================================================

from __future__ import annotations
from python_forestacion.entidades.cultivos.cultivo import Cultivo

class CultivoFactory:
    """Fábrica de instancias de Cultivo.

    Permite crear cultivos específicos sin necesidad de instanciarlos directamente.
    Proporciona un método centralizado `crear_cultivo` que recibe el nombre de la especie
    y devuelve el objeto correspondiente.
    """
    @staticmethod
    def crear_cultivo(especie: str) -> Cultivo:
        """Crea un cultivo según la especie indicada.

        Args:
            especie (str): Nombre de la especie a crear. Valores válidos: "Pino", "Lechuga",
                           "Olivo", "Zanahoria".

        Raises:
            ValueError: Si la especie no está registrada en la fábrica.

        Returns:
            Cultivo: Instancia del cultivo correspondiente.
        """
        factories = {
            "Pino": CultivoFactory._crear_pino,
            "Lechuga": CultivoFactory._crear_lechuga,
            "Olivo": CultivoFactory._crear_olivo,
            "Zanahoria": CultivoFactory._crear_zanahoria,
        }
        if especie not in factories:
            raise ValueError(f"Especie desconocida: {especie}")
        return factories[especie]()

    @staticmethod
    def _crear_pino() -> "Pino":
        """Crea un Pino con valores por defecto."""
        from python_forestacion.entidades.cultivos.pino import Pino
        return Pino(variedad="Parana")

    @staticmethod
    def _crear_lechuga() -> "Lechuga":
        """Crea una Lechuga con valores por defecto."""
        from python_forestacion.entidades.cultivos.lechuga import Lechuga
        return Lechuga(variedad="Mantecosa")

    @staticmethod
    def _crear_olivo() -> "Olivo":
        """Crea un Olivo con tipo de aceituna por defecto (Arbequina)."""
        from python_forestacion.entidades.cultivos.olivo import Olivo
        from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna
        return Olivo(tipo_aceituna=TipoAceituna.ARBEQUINA)

    @staticmethod
    def _crear_zanahoria() -> "Zanahoria":
        """Crea una Zanahoria con baby_carrot=False por defecto."""
        from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
        return Zanahoria(baby_carrot=False)


################################################################################
# DIRECTORIO: patrones/observer
################################################################################

# ==============================================================================
# ARCHIVO 32/67: _init_.py
# Directorio: patrones/observer
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/observer/_init_.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 33/67: observable.py
# Directorio: patrones/observer
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/observer/observable.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 34/67: observer.py
# Directorio: patrones/observer
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/observer/observer.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: patrones/observer/eventos
################################################################################

# ==============================================================================
# ARCHIVO 35/67: __init__.py
# Directorio: patrones/observer/eventos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/observer/eventos/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 36/67: evento_plantacion.py
# Directorio: patrones/observer/eventos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/observer/eventos/evento_plantacion.py
# ==============================================================================

from dataclasses import dataclass
from datetime import datetime
from typing import Literal

@dataclass(frozen=True)
class EventoPlantacion:
    accion: Literal["regar", "fumigar", "cosechar"]
    detalle: str
    timestamp: datetime

"""Representa un evento o acción realizada en una plantación.

    Attributes:
        accion (Literal["regar", "fumigar", "cosechar"]): Tipo de acción realizada.
        detalle (str): Información adicional o descripción del evento.
        timestamp (datetime): Momento exacto en que ocurrió el evento.
"""

# ==============================================================================
# ARCHIVO 37/67: evento_sensor.py
# Directorio: patrones/observer/eventos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/observer/eventos/evento_sensor.py
# ==============================================================================

from dataclasses import dataclass
from datetime import datetime
from typing import Literal

@dataclass(frozen=True)
class EventoSensor:
    """Representa un evento generado por un sensor.

    Attributes:
        tipo (Literal["temp", "hum"]): Tipo de medición, ya sea temperatura ("temp") o humedad ("hum").
        valor (float): Valor medido por el sensor.
        timestamp (datetime): Momento exacto en que se generó el evento.
    """
    tipo: Literal["temp", "hum"]
    valor: float
    timestamp: datetime


################################################################################
# DIRECTORIO: patrones/singleton
################################################################################

# ==============================================================================
# ARCHIVO 38/67: _init_.py
# Directorio: patrones/singleton
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/singleton/_init_.py
# ==============================================================================




################################################################################
# DIRECTORIO: patrones/strategy
################################################################################

# ==============================================================================
# ARCHIVO 39/67: _init_.py
# Directorio: patrones/strategy
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/strategy/_init_.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 40/67: absorcion_agua_strategy.py
# Directorio: patrones/strategy
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/strategy/absorcion_agua_strategy.py
# ==============================================================================

from __future__ import annotations
from abc import ABC, abstractmethod
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo


class AbsorcionAguaStrategy(ABC):
    """Interfaz Strategy para calcular la absorción de agua de un cultivo.

    Esta clase define el contrato que deben cumplir las estrategias de cálculo de
    absorción de agua, permitiendo variar la lógica según tipo de cultivo, condiciones
    climáticas u otras reglas específicas.

    Método obligatorio:
        - calcular_absorcion: retorna la cantidad de litros que absorbe un cultivo
          bajo determinadas condiciones ambientales.
    """

    @abstractmethod
    def calcular_absorcion(
        self,
        fecha: date,
        temperatura: float,
        humedad: float,
        cultivo: "Cultivo",
    ) -> int:
        """
        Retorna cuanta agua (L) absorbe el cultivo bajo las condiciones indicadas.
        """
        raise NotImplementedError


################################################################################
# DIRECTORIO: patrones/strategy/impl
################################################################################

# ==============================================================================
# ARCHIVO 41/67: __init__.py
# Directorio: patrones/strategy/impl
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/strategy/impl/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 42/67: absorcion_constante_strategy.py
# Directorio: patrones/strategy/impl
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/strategy/impl/absorcion_constante_strategy.py
# ==============================================================================

from __future__ import annotations
from datetime import date
from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy


class AbsorcionConstanteStrategy(AbsorcionAguaStrategy):
    """Estrategia constante: siempre la misma absorcion en litros."""

    def __init__(self, cantidad_constante: int) -> None:
        """
        Inicializa la estrategia con un valor fijo de absorción.

        Args:
            cantidad_constante (int): Litros constantes que absorbe el cultivo.

        Raises:
            ValueError: Si la cantidad_constante es negativa.
        """
        if int(cantidad_constante) < 0:
            raise ValueError("cantidad_constante debe ser >= 0")
        self._cantidad = int(cantidad_constante)

    def calcular_absorcion(
        self, fecha: date, temperatura: float, humedad: float, cultivo: "Cultivo"
    ) -> int:
        """
        Retorna la cantidad constante de agua absorbida.

        Args:
            fecha (date): Fecha del cálculo (no utilizada en esta estrategia).
            temperatura (float): Temperatura ambiente (no utilizada).
            humedad (float): Humedad relativa (no utilizada).
            cultivo (Cultivo): Cultivo evaluado (no utilizada).

        Returns:
            int: Litros de agua absorbidos (constante).
        """
        return self._cantidad

# ==============================================================================
# ARCHIVO 43/67: absorcion_seasonal_strategy.py
# Directorio: patrones/strategy/impl
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/patrones/strategy/impl/absorcion_seasonal_strategy.py
# ==============================================================================

from __future__ import annotations
from datetime import date
from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy
from python_forestacion.constantes import (
    MES_INICIO_VERANO,
    MES_FIN_VERANO,
    ABSORCION_SEASONAL_VERANO,
    ABSORCION_SEASONAL_INVIERNO,
)


class AbsorcionSeasonalStrategy(AbsorcionAguaStrategy):
    """Estrategia de absorción de agua basada en la estación del año.

    Esta estrategia aumenta la absorción de agua durante los meses de verano
    y reduce la absorción durante los meses de invierno.

    Detalles:
        - Verano: meses comprendidos entre MES_INICIO_VERANO y MES_FIN_VERANO.
        - Invierno: cualquier otro mes.

    Ejemplo de uso:
        estrategia = AbsorcionSeasonalStrategy()
        litros = estrategia.calcular_absorcion(fecha, temperatura, humedad, cultivo)
    """
    def calcular_absorcion(
        self, fecha: date, temperatura: float, humedad: float, cultivo: "Cultivo"
    ) -> int:
        """
        Calcula la cantidad de agua (L) absorbida por un cultivo según la estación.

        Args:
            fecha (date): Fecha del cálculo.
            temperatura (float): Temperatura ambiente (no utilizada en esta estrategia).
            humedad (float): Humedad relativa (no utilizada en esta estrategia).
            cultivo (Cultivo): Cultivo evaluado (no utilizada en esta estrategia).

        Returns:
            int: Litros de agua absorbidos, mayor en verano, menor en invierno.
        """
        mes = fecha.month
        if MES_INICIO_VERANO <= mes <= MES_FIN_VERANO:
            return int(ABSORCION_SEASONAL_VERANO)
        return int(ABSORCION_SEASONAL_INVIERNO)


################################################################################
# DIRECTORIO: riego
################################################################################

# ==============================================================================
# ARCHIVO 44/67: _init_.py
# Directorio: riego
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/riego/_init_.py
# ==============================================================================




################################################################################
# DIRECTORIO: riego/control
################################################################################

# ==============================================================================
# ARCHIVO 45/67: _init_.py
# Directorio: riego/control
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/riego/control/_init_.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 46/67: control_riego_task.py
# Directorio: riego/control
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/riego/control/control_riego_task.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: riego/sensores
################################################################################

# ==============================================================================
# ARCHIVO 47/67: _init_.py
# Directorio: riego/sensores
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/riego/sensores/_init_.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 48/67: humedad_reader_task.py
# Directorio: riego/sensores
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/riego/sensores/humedad_reader_task.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 49/67: temperatura_reader_task.py
# Directorio: riego/sensores
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/riego/sensores/temperatura_reader_task.py
# ==============================================================================

from __future__ import annotations

import threading
import time
import random
from typing import Final

from python_forestacion.patrones.observer.observable import Observable
from python_forestacion.constantes import (
    INTERVALO_SENSOR_TEMPERATURA,
    SENSOR_TEMP_MIN,
    SENSOR_TEMP_MAX,
)

class TemperaturaReaderTask(threading.Thread, Observable[float]):
    """
    Hilo que simula un sensor de temperatura.

    Funcionalidad:
        - Genera un valor de temperatura (float) cada INTERVALO_SENSOR_TEMPERATURA segundos.
        - Con una probabilidad definida (PROB_TEMP_EN_RANGO) genera valores dentro del rango de riego.
        - Notifica a todos los observadores suscritos con el valor generado.
        - Corre como hilo daemon para no bloquear la aplicación principal.

    Observadores:
        - Implementa Observable[float], por lo que los observers reciben valores de tipo float.

    Métodos principales:
        run(): Bucle principal del hilo que genera y notifica valores.
        detener(): Señala al hilo para que deje de ejecutarse.
    """
    _NOMBRE: Final[str] = "TemperaturaReaderTask"

    def __init__(self) -> None:
        """
        Inicializa el hilo de lectura de temperatura.

        Configura el threading.Thread y Observable, y prepara el evento de detención.
        """
        threading.Thread.__init__(self, name=self._NOMBRE, daemon=True)
        Observable.__init__(self)
        self._detenido = threading.Event()

    def run(self) -> None:
        """
        Bucle principal del hilo.

        Cada INTERVALO_SENSOR_TEMPERATURA segundos:
            - Genera un valor de temperatura:
                - Dentro del rango de riego con probabilidad PROB_TEMP_EN_RANGO
                - Fuera del rango de riego con probabilidad 1 - PROB_TEMP_EN_RANGO
            - Notifica a todos los observadores suscritos con el valor.
        """
        from python_forestacion.constantes import (
            DEBUG_RIEGO, PROB_TEMP_EN_RANGO, TEMP_MIN_RIEGO, TEMP_MAX_RIEGO
        )
        while not self._detenido.is_set():
            if random.random() < PROB_TEMP_EN_RANGO:
                valor = round(random.uniform(TEMP_MIN_RIEGO, TEMP_MAX_RIEGO), 1)
            else:
                valor = round(random.uniform(SENSOR_TEMP_MIN, SENSOR_TEMP_MAX), 1)

            if DEBUG_RIEGO:
                print(f"[TEMP] {valor}°C")

            self.notificar_observadores(valor)
            time.sleep(INTERVALO_SENSOR_TEMPERATURA)

    def detener(self) -> None:
        """
        Señala al hilo para que se detenga en el próximo ciclo.

        No hace join; quien llame al método puede unirse al hilo si lo desea.
        """
        self._detenido.set()


################################################################################
# DIRECTORIO: servicios
################################################################################

# ==============================================================================
# ARCHIVO 50/67: _init_.py
# Directorio: servicios
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/_init_.py
# ==============================================================================




################################################################################
# DIRECTORIO: servicios/cultivos
################################################################################

# ==============================================================================
# ARCHIVO 51/67: _init_.py
# Directorio: servicios/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/_init_.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 52/67: arbol_service.py
# Directorio: servicios/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/arbol_service.py
# ==============================================================================

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

from python_forestacion.servicios.cultivos.cultivo_service import CultivoService

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.arbol import Arbol

class ArbolService(CultivoService):
    """
    Servicio base para árboles.

    Extiende CultivoService agregando lógica de crecimiento en altura
    después de absorber agua. Es un servicio abstracto que define un hook
    para determinar cuánto crece un árbol específico por cada riego.

    Uso:
        - Subclases deben sobrescribir `_delta_crecimiento_por_riego()` para
          definir el crecimiento particular de cada tipo de árbol.
    
    Métodos principales:
        absorver_agua(cultivo, fecha, temperatura, humedad)
            Aplica la absorción de agua usando la estrategia y luego aumenta
            la altura del árbol según el delta definido.
        
        _delta_crecimiento_por_riego()
            Hook que retorna la cantidad de metros que el árbol crece por riego.
            Por defecto retorna 0.0, debe sobrescribirse en subclases.
    """

    def absorver_agua(self, cultivo: "Arbol", fecha: date, temperatura: float, humedad: float) -> int:
        """
        Hace que el árbol absorba agua y crezca en altura.

        Parámetros:
            cultivo: instancia de Arbol a regar.
            fecha: fecha actual del riego.
            temperatura: temperatura del ambiente.
            humedad: humedad relativa del ambiente.

        Retorna:
            Cantidad de litros absorbidos por el árbol.

        Lógica:
            1. Llama a la estrategia de absorción base.
            2. Incrementa la altura del árbol usando `_delta_crecimiento_por_riego()`.
        """
        litros = super().absorver_agua(cultivo, fecha, temperatura, humedad)
        cultivo.set_altura(cultivo.get_altura() + self._delta_crecimiento_por_riego())
        return litros

    def _delta_crecimiento_por_riego(self) -> float:
        """
        Hook a sobrescribir por árbol concreto.

        Retorna:
            Cantidad de metros que el árbol crece tras un riego.
            Por defecto 0.0 (sin crecimiento).
        """
        return 0.0

# ==============================================================================
# ARCHIVO 53/67: cultivo_service.py
# Directorio: servicios/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/cultivo_service.py
# ==============================================================================

from __future__ import annotations
from abc import ABC, abstractmethod
from datetime import date
from typing import Optional

class CultivoService(ABC):
    """
    Servicio base para cultivos agrícolas o forestales.

    Esta clase proporciona funcionalidad común para:
        - Aplicar la absorción de agua a un cultivo usando una estrategia inyectada.
        - Mostrar información básica del cultivo.

    La estrategia de absorción permite que cada tipo de cultivo
    defina su propio comportamiento (constante, estacional, etc.).

    Atributos:
        _estrategia_absorcion: instancia de una estrategia que implemente
            el cálculo de absorción de agua.
    """

    def __init__(self, estrategia_absorcion):
        """
        Inicializa el servicio con la estrategia de absorción proporcionada.

        Parámetros:
            estrategia_absorcion: objeto que implementa el método
                calcular_absorcion(fecha, temperatura, humedad, cultivo) -> int
        """
        self._estrategia_absorcion = estrategia_absorcion

    def absorver_agua(
        self,
        cultivo,
        fecha: Optional[date] = None,
        temperatura: Optional[float] = None,
        humedad: Optional[float] = None,
    ) -> int:
        """
        Aplica la absorción de agua al cultivo según la estrategia inyectada.

        Parámetros:
            cultivo: instancia del cultivo a regar.
            fecha: fecha del riego (opcional, por defecto hoy).
            temperatura: temperatura ambiente (opcional, según estrategia).
            humedad: humedad ambiente (opcional, según estrategia).

        Retorna:
            Litros de agua absorbidos por el cultivo.
        """
        if fecha is None:
            fecha = date.today()

        litros = self._estrategia_absorcion.calcular_absorcion(
            fecha, temperatura, humedad, cultivo
        )
        cultivo.set_agua(cultivo.get_agua() + litros)
        return litros

    def mostrar_datos(self, cultivo) -> None:
        """
        Muestra información básica del cultivo.

        Parámetros:
            cultivo: instancia del cultivo a mostrar.

        Información mostrada:
            - Nombre del cultivo.
            - Superficie ocupada (m²).
            - Agua almacenada (L).
        """
        print(f"Cultivo: {type(cultivo).__name__}")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")

# ==============================================================================
# ARCHIVO 54/67: cultivo_service_registry.py
# Directorio: servicios/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/cultivo_service_registry.py
# ==============================================================================

from __future__ import annotations

from typing import Callable, Dict, Type

from python_forestacion.entidades.cultivos.cultivo import Cultivo


class CultivoServiceRegistry:
    """
    Registro simple de servicios de cultivos.

    Este registro mapea tipos concretos de Cultivo a funciones proporcionadas
    por sus servicios específicos (p.ej., PinoService, LechugaService).

    Propósitos principales:
        - Absorber agua: llama al método correspondiente del servicio.
        - Mostrar datos: llama al método de visualización del servicio.
    
    Atributos:
        _absorber_agua_handlers: Dict[Type[Cultivo], Callable[[Cultivo], int]]
            Mapea un tipo de cultivo a la función que aplica la absorción de agua.
        _mostrar_datos_handlers: Dict[Type[Cultivo], Callable[[Cultivo], None]]
            Mapea un tipo de cultivo a la función que muestra sus datos.
    """

    def __init__(self) -> None:
        """Inicializa los diccionarios internos de handlers vacíos."""
        self._absorber_agua_handlers: Dict[Type[Cultivo], Callable[[Cultivo], int]] = {}
        self._mostrar_datos_handlers: Dict[Type[Cultivo], Callable[[Cultivo], None]] = {}

    def registrar_absorber_handler(
        self,
        tipo: Type[Cultivo],
        funcion: Callable[[Cultivo], int],
    ) -> None:
        """
        Registra el handler para absorber agua de un tipo de cultivo concreto.
        Parámetros:
            tipo: clase concreta de Cultivo.
            funcion: función que recibe un cultivo y devuelve los litros absorbidos.
        """
        self._absorber_agua_handlers[tipo] = funcion

    def registrar_mostrar_handler(
        self,
        tipo: Type[Cultivo],
        funcion: Callable[[Cultivo], None],
    ) -> None:
        """
        Registra el handler para mostrar datos de un tipo de cultivo concreto.
        Parámetros:
            tipo: clase concreta de Cultivo.
            funcion: función que recibe un cultivo y muestra su información.
        """
        self._mostrar_datos_handlers[tipo] = funcion

    def absorber_agua(self, cultivo: Cultivo) -> int:
        """
        Ejecuta el handler registrado para el tipo concreto del cultivo.
        Retorna los litros absorbidos (int).
        Parámetros:
            cultivo: instancia del cultivo a regar.
        Lanza:
            ValueError si no se registró un handler para el tipo de cultivo.
        """
        tipo = type(cultivo)
        if tipo not in self._absorber_agua_handlers:
            raise ValueError(f"Tipo no registrado para absorber_agua: {tipo}")
        return self._absorber_agua_handlers[tipo](cultivo)

    def mostrar_datos(self, cultivo: Cultivo) -> None:
        """
        Ejecuta el handler de mostrado para el tipo concreto del cultivo.
        Parámetros:
            cultivo: instancia del cultivo a mostrar.

        Lanza:
            ValueError si no se registró un handler para el tipo de cultivo.
        """
        tipo = type(cultivo)
        if tipo not in self._mostrar_datos_handlers:
            raise ValueError(f"Tipo no registrado para mostrar_datos: {tipo}")
        self._mostrar_datos_handlers[tipo](cultivo)

# ==============================================================================
# ARCHIVO 55/67: lechuga_service.py
# Directorio: servicios/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/lechuga_service.py
# ==============================================================================

from __future__ import annotations

from datetime import date

from python_forestacion.constantes import ABSORCION_CONST_LECHUGA
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import (
    AbsorcionConstanteStrategy,
)
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService


class LechugaService(CultivoService):
    """
    Servicio especializado para el manejo de cultivos de Lechuga.

    Funcionalidad principal:
        - Calcula la absorción de agua usando una estrategia constante (ABSORCION_CONST_LECHUGA litros por riego).
        - Permite mostrar información detallada del cultivo.

    Métodos:
        absorver_agua(cultivo: Lechuga) -> int:
            Calcula y aplica la absorción de agua según la estrategia constante,
            actualizando el agua almacenada en el cultivo.

        mostrar_datos(cultivo: Lechuga):
            Imprime información relevante del cultivo:
                - Superficie ocupada.
                - Agua almacenada.
                - Variedad (si aplica).
                - Si está en invernadero (si aplica).
    """

    def __init__(self) -> None:
        """
        Inicializa el servicio con la estrategia de absorción constante.
        """
        self._estrategia = AbsorcionConstanteStrategy(ABSORCION_CONST_LECHUGA)
        try:
            super().__init__(self._estrategia)
        except TypeError:
            pass

    def absorver_agua(self, cultivo: Lechuga) -> int:
        """
        Hace que la lechuga absorba agua según la estrategia constante.

        Parámetros:
            cultivo: instancia de Lechuga a regar.

        Retorna:
            Litros de agua absorbidos (int).
        """
        hoy = date.today()
        temperatura = 12.0
        humedad = 40.0

        litros = self._estrategia.calcular_absorcion(hoy, temperatura, humedad, cultivo)
        cultivo.set_agua(cultivo.get_agua() + litros)
        return litros

    def mostrar_datos(self, cultivo: Lechuga) -> None:
        """
        Muestra datos específicos de la Lechuga.
        Parámetros:
            cultivo: instancia de Lechuga.
        """
        print("Cultivo: Lechuga")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")
        if hasattr(cultivo, "get_variedad"):
            print(f"Variedad: {cultivo.get_variedad()}")
        if hasattr(cultivo, "is_invernadero"):
            print(f"Invernadero: {cultivo.is_invernadero()}")
        print()

# ==============================================================================
# ARCHIVO 56/67: olivo_service.py
# Directorio: servicios/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/olivo_service.py
# ==============================================================================

from __future__ import annotations
from datetime import date
from typing import Optional

from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy
from python_forestacion.constantes import CRECIMIENTO_OLIVO_POR_RIEGO

class OlivoService(ArbolService):
    """
    Servicio especializado para el manejo de cultivos de Olivo.

    Funcionalidad principal:
        - Calcula la absorción de agua usando una estrategia estacional.
        - Incrementa la altura del olivo tras cada riego, con crecimiento más lento que el Pino.
        - Permite mostrar información detallada del cultivo.

    Métodos:
        absorver_agua(cultivo: Olivo, fecha: Optional[date], 
                      temperatura: Optional[float], humedad: Optional[float]) -> int:
            Calcula y aplica la absorción de agua según la estrategia estacional,
            incrementando la altura del olivo en CRECIMIENTO_OLIVO_POR_RIEGO.

        mostrar_datos(cultivo: Olivo):
            Imprime información relevante del cultivo:
                - Superficie ocupada.
                - Agua almacenada.
                - Altura del olivo.
                - Tipo de aceituna.
    """
    def __init__(self) -> None:
        """
        Inicializa el servicio con la estrategia de absorción estacional.
        """
        super().__init__(AbsorcionSeasonalStrategy())

    def absorver_agua(self, cultivo: Olivo, fecha: Optional[date] = None,
                      temperatura: Optional[float] = None,
                      humedad: Optional[float] = None) -> int:
        """
        Hace que el olivo absorba agua según la estrategia estacional
        y crezca en altura.

        Parámetros:
            cultivo: instancia de Olivo a regar.
            fecha: fecha del riego (opcional).
            temperatura: temperatura ambiente (opcional).
            humedad: humedad ambiente (opcional).

        Retorna:
            Litros de agua absorbidos (int).
        """
        litros = super().absorver_agua(cultivo, fecha, temperatura, humedad)
        cultivo.set_altura(round(cultivo.get_altura() + CRECIMIENTO_OLIVO_POR_RIEGO, 2))
        return litros

    def mostrar_datos(self, cultivo: Olivo) -> None:
        """
        Muestra información detallada del cultivo en consola.

        Parámetros:
            cultivo: instancia de Olivo.
        """
        print("Cultivo: Olivo")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")
        print(f"Altura: {cultivo.get_altura()} m")
        print(f"Tipo de aceituna: {cultivo.get_tipo_aceituna().name.title()}")

# ==============================================================================
# ARCHIVO 57/67: pino_service.py
# Directorio: servicios/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/pino_service.py
# ==============================================================================

from __future__ import annotations

# Standard library
from datetime import date

# Local application
from python_forestacion.constantes import CRECIMIENTO_PINO_POR_RIEGO
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import (
    AbsorcionSeasonalStrategy,
)
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService


class PinoService(CultivoService):
    """
    Servicio especializado para el manejo de cultivos de Pino.

    Funcionalidad principal:
        - Calcula la absorción de agua usando una estrategia estacional
          (mayor en verano, menor en invierno).
        - Al absorber agua, el Pino crece en altura según CRECIMIENTO_PINO_POR_RIEGO.
        - Permite mostrar información detallada del cultivo.

    Métodos:
        absorver_agua(cultivo: Pino) -> int:
            Calcula y aplica la absorción de agua, incrementando la altura del pino.
        
        mostrar_datos(cultivo: Pino):
            Imprime información relevante del cultivo:
                - Superficie ocupada.
                - Agua almacenada.
                - Altura del pino.
                - Variedad del pino.
    """

    def __init__(self) -> None:
        """
        Inicializa el servicio con la estrategia de absorción estacional.
        """
        self._estrategia = AbsorcionSeasonalStrategy()
        try:
            super().__init__(self._estrategia)
        except TypeError:
            pass

    def absorver_agua(self, cultivo: Pino) -> int:
        """
        Hace que el pino absorba agua según la estrategia estacional y
        crezca en altura.

        Parámetros:
            cultivo: instancia de Pino a regar.

        Retorna:
            Litros de agua absorbidos (int).
        """
        hoy = date.today()
        temperatura = 12.0
        humedad = 40.0

        litros = self._estrategia.calcular_absorcion(hoy, temperatura, humedad, cultivo)
        cultivo.set_agua(cultivo.get_agua() + litros)

        if hasattr(cultivo, "get_altura") and hasattr(cultivo, "set_altura"):
            cultivo.set_altura(cultivo.get_altura() + CRECIMIENTO_PINO_POR_RIEGO)

        return litros

    def mostrar_datos(self, cultivo: Pino) -> None:
        """
        Muestra datos específicos del Pino.
        Parámetros:
            cultivo: instancia de Pino.
        """
        print("Cultivo: Pino")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")
        if hasattr(cultivo, "get_altura"):
            print(f"Altura: {cultivo.get_altura():.2f} m")
        if hasattr(cultivo, "get_variedad"):
            print(f"Variedad: {cultivo.get_variedad()}")
        print()

# ==============================================================================
# ARCHIVO 58/67: zanahoria_service.py
# Directorio: servicios/cultivos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/cultivos/zanahoria_service.py
# ==============================================================================

from __future__ import annotations
from datetime import date
from typing import Optional

from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy
from python_forestacion.constantes import ABSORCION_CONST_ZANAHORIA

class ZanahoriaService(CultivoService):
    """
    Servicio especializado para el manejo de cultivos de Zanahoria.

    Funcionalidad principal:
        - Calcula la absorción de agua usando una estrategia constante.
        - Permite mostrar información detallada del cultivo.
        - Se asegura de que solo se manejen instancias de Zanahoria.

    Métodos:
        absorver_agua(cultivo, fecha=None, temperatura=None, humedad=None) -> int:
            Retorna los litros de agua absorbidos por la zanahoria según la estrategia constante.
        
        mostrar_datos(cultivo):
            Imprime información relevante del cultivo:
                - Superficie ocupada.
                - Agua almacenada.
                - Si es baby carrot.
                - Si está en invernadero.
    """

    def __init__(self) -> None:
        """
        Inicializa el servicio con la estrategia de absorción constante
        definida en ABSORCION_CONST_ZANAHORIA.
        """
        super().__init__(AbsorcionConstanteStrategy(ABSORCION_CONST_ZANAHORIA))

    def absorver_agua(self, cultivo: Zanahoria, fecha: Optional[date] = None,
                      temperatura: Optional[float] = None,
                      humedad: Optional[float] = None) -> int:
        return super().absorver_agua(cultivo, fecha, temperatura, humedad)
    """
        Calcula la cantidad de agua absorbida por el cultivo.

        Parámetros:
            cultivo: instancia de Zanahoria.
            fecha: fecha opcional de la absorción (no usada en estrategia constante).
            temperatura: temperatura opcional (no usada).
            humedad: humedad opcional (no usada).

        Retorna:
            Litros de agua absorbidos (int).
        """

    def mostrar_datos(self, cultivo: Zanahoria) -> None:
        """
        Muestra información detallada del cultivo en consola.

        Parámetros:
            cultivo: instancia de Zanahoria.
        """
        print("Cultivo: Zanahoria")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")
        print(f"Es baby carrot: {cultivo.is_baby_carrot()}")
        print(f"Invernadero: {cultivo.is_invernadero()}")


################################################################################
# DIRECTORIO: servicios/negocio
################################################################################

# ==============================================================================
# ARCHIVO 59/67: _init_.py
# Directorio: servicios/negocio
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/negocio/_init_.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 60/67: fincas_service.py
# Directorio: servicios/negocio
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/negocio/fincas_service.py
# ==============================================================================

from __future__ import annotations
from typing import Dict, Optional, Type, TypeVar, List

from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.servicios.negocio.paquete import Paquete

T = TypeVar("T")

class FincasService:
    """Service de alto nivel para múltiples fincas (registros)."""
    def __init__(self) -> None:
        self._fincas: Dict[int, RegistroForestal] = {}

    def add_finca(self, registro: RegistroForestal) -> None:
        self._fincas[registro.get_id_padron()] = registro

    def buscar_finca(self, id_padron: int) -> Optional[RegistroForestal]:
        return self._fincas.get(id_padron)

    def fumigar(self, id_padron: int, plaguicida: str) -> None:
        reg = self.buscar_finca(id_padron)
        if not reg:
            print(f"[WARN] Finca {id_padron} no encontrada (fumigar).")
            return
        print(f"Fumigando plantacion con: {plaguicida}")

    def cosechar_yempaquetar(self, tipo: Type[T]) -> Paquete[T]:
        """Remueve de TODAS las fincas los cultivos del tipo dado y los empaqueta."""
        recolectados: List[T] = []
        for reg in self._fincas.values():
            plantacion = reg.get_plantacion()
            removidos = plantacion.remove_cultivos_por_tipo(tipo)
            recolectados.extend(removidos)  
        print(f"\nCOSECHANDO {len(recolectados)} unidades de {tipo}")
        return Paquete[T](recolectados)
    
"""
    Servicio de alto nivel para la gestión de múltiples fincas (registros forestales).

    Permite:
    - Añadir y buscar fincas por su padrón catastral.
    - Ejecutar operaciones sobre las plantaciones, como fumigar o cosechar.
    - Empaquetar cosechas por tipo de cultivo.

    Atributos:
        _fincas (Dict[int, RegistroForestal]): Diccionario que mapea
            el ID del padrón a un registro forestal.

    Métodos:
        __init__()
            Inicializa el servicio con un diccionario vacío de fincas.

        add_finca(registro: RegistroForestal) -> None
            Agrega un registro forestal al servicio usando su ID de padrón como clave.

        buscar_finca(id_padron: int) -> Optional[RegistroForestal]
            Busca y retorna un registro por su ID de padrón.
            Retorna None si no existe.

        fumigar(id_padron: int, plaguicida: str) -> None
            Aplica fumigación a la plantación de la finca indicada.
            Muestra un mensaje de advertencia si la finca no se encuentra.

        cosechar_yempaquetar(tipo: Type[T]) -> Paquete[T]
            Recolecta todos los cultivos de tipo `tipo` de todas las fincas,
            los remueve de las plantaciones y devuelve un `Paquete` con ellos.
            Imprime la cantidad cosechada.
    """

# ==============================================================================
# ARCHIVO 61/67: paquete.py
# Directorio: servicios/negocio
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/negocio/paquete.py
# ==============================================================================

from __future__ import annotations
from typing import Generic, TypeVar, List

T = TypeVar("T")

class Paquete(Generic[T]):
    """
    Caja genérica tipo-segura para empaquetado de cosecha.

    Cada instancia de Paquete almacena una lista de items del mismo tipo `T`.
    Mantiene un contador de paquetes para asignar un ID único automáticamente.

    Atributos:
        _id (int): Identificador único del paquete.
        _items (List[T]): Lista de elementos empaquetados.
        _contador (int, class-level): Contador de paquetes creados.

    Métodos:
        __init__(items: List[T])
            Crea un nuevo paquete con los elementos proporcionados.
            Asigna un ID único automáticamente.
        
        get_id() -> int
            Retorna el ID único del paquete.
        
        get_items() -> List[T]
            Retorna una copia de la lista de elementos dentro del paquete.
        
        cantidad() -> int
            Retorna la cantidad de elementos contenidos en el paquete.
        
        mostrar_contenido_caja() -> None
            Imprime información resumida del paquete:
            - Tipo de elementos
            - Cantidad de elementos
            - ID del paquete
            Indica si la caja está vacía.
    """
    _contador = 0

    def __init__(self, items: List[T]) -> None:
        Paquete._contador += 1
        self._id = Paquete._contador
        self._items: List[T] = list(items)

    def get_id(self) -> int:
        return self._id

    def get_items(self) -> List[T]:
        return list(self._items)

    def cantidad(self) -> int:
        return len(self._items)

    def mostrar_contenido_caja(self) -> None:
        print("\nContenido de la caja:")
        if not self._items:
            print("  (vacía)")
            return
        tipo = type(self._items[0]).__name__
        print(f"  Tipo: {tipo}")
        print(f"  Cantidad: {len(self._items)}")
        print(f"  ID Paquete: {self._id}")


################################################################################
# DIRECTORIO: servicios/personal
################################################################################

# ==============================================================================
# ARCHIVO 62/67: _init_.py
# Directorio: servicios/personal
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/personal/_init_.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 63/67: trabajador_service.py
# Directorio: servicios/personal
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/personal/trabajador_service.py
# ==============================================================================

from __future__ import annotations

from datetime import date
from typing import List, Iterable

from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.herramienta import Herramienta
from python_forestacion.entidades.personal.tarea import Tarea


class TrabajadorService:
    """Service Layer para operaciones de personal."""

    @staticmethod
    def asignar_apto_medico(
        trabajador: Trabajador,
        apto: bool,
        fecha_emision: date,
        observaciones: str | None = None
    ) -> None:
        """
        Asigna/actualiza apto médico a un trabajador.

        Args:
            trabajador: Instancia de Trabajador.
            apto: True si está apto, False si no.
            fecha_emision: Fecha del certificado.
            observaciones: Notas del médico.
        """
        trabajador.set_apto_medico(AptoMedico(apto=apto, fecha_emision=fecha_emision, observaciones=observaciones))

    @staticmethod
    def trabajar(
        trabajador: Trabajador,
        fecha: date,
        util: Herramienta
    ) -> bool:
        """
        Ejecuta las tareas del día si el trabajador tiene apto médico.

        - Orden: ID descendente
        - Marca tareas del día como completadas
        - Imprime ejecución con la herramienta utilizada

        Returns:
            True si ejecutó tareas (tenía apto), False si no.
        """
        apto = trabajador.get_apto_medico()
        if apto is None or not apto.esta_apto():
            return False

        tareas_del_dia: List[Tarea] = [t for t in trabajador.get_tareas() if t.get_fecha_programada() == fecha]
        tareas_del_dia.sort(key=TrabajadorService._obtener_id_tarea, reverse=True)

        for t in tareas_del_dia:
            print(f"El trabajador {trabajador.get_nombre()} realizo la tarea {t.get_id()} {t.get_descripcion()} con herramienta: {util.get_nombre()}")
            t.marcar_completada()

        return True

    @staticmethod
    def _obtener_id_tarea(t: Tarea) -> int:
        """Método nombrado (evita lambda) para ordenar por ID."""
        return t.get_id()
    """
    Retorna el ID de una tarea para permitir ordenar por este atributo.

    Args:
        t (Tarea): La tarea de la que se obtiene el ID.

    Returns:
        int: ID de la tarea.
    """


################################################################################
# DIRECTORIO: servicios/terrenos
################################################################################

# ==============================================================================
# ARCHIVO 64/67: _init_.py
# Directorio: servicios/terrenos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/terrenos/_init_.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 65/67: plantacion_service.py
# Directorio: servicios/terrenos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/terrenos/plantacion_service.py
# ==============================================================================

from __future__ import annotations
from typing import Type

from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria

from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory
from python_forestacion.servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry

from python_forestacion.servicios.cultivos.pino_service import PinoService
from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
from python_forestacion.servicios.cultivos.olivo_service import OlivoService
from python_forestacion.servicios.cultivos.zanahoria_service import ZanahoriaService

from python_forestacion.constantes import (
    AGUA_MINIMA,
    CONSUMO_AGUA_POR_RIEGO,
)


class PlantacionService:
    """
    Servicio de alto nivel para operar sobre una Plantación:
      - plantar() usando Factory Method
      - regar() consumiendo agua y delegando absorción al Registry/Servicios (Strategy + Registry)
      - fumigar() (mensaje demostrativo)
    También se encarga de registrar handlers en el CultivoServiceRegistry (Singleton + Registry).
    """

    def __init__(self) -> None:
        self._registry = CultivoServiceRegistry()

        self._pino_service = PinoService()
        self._lechuga_service = LechugaService()
        self._olivo_service = OlivoService()
        self._zanahoria_service = ZanahoriaService()

        self._registrar_en_registry()


    def _registrar_en_registry(self) -> None:
        """
        Registra funciones de absorción y de 'mostrar_datos' por tipo concreto
        en el CultivoServiceRegistry. Evita usar isinstance() en tiempo de ejecución.
        """
        self._registry.registrar_absorber_handler(Pino, self._pino_service.absorver_agua)
        self._registry.registrar_absorber_handler(Lechuga, self._lechuga_service.absorver_agua)
        self._registry.registrar_absorber_handler(Olivo, self._olivo_service.absorver_agua)
        self._registry.registrar_absorber_handler(Zanahoria, self._zanahoria_service.absorver_agua)

        self._registry.registrar_mostrar_handler(Pino, self._pino_service.mostrar_datos)
        self._registry.registrar_mostrar_handler(Lechuga, self._lechuga_service.mostrar_datos)
        self._registry.registrar_mostrar_handler(Olivo, self._olivo_service.mostrar_datos)
        self._registry.registrar_mostrar_handler(Zanahoria, self._zanahoria_service.mostrar_datos)


    def plantar(self, plantacion: Plantacion, especie: str, cantidad: int) -> None:
        """
    Planta 'cantidad' de cultivos de la especie indicada dentro de la plantación.

    Comportamiento:
        - Verifica que la cantidad sea positiva.
        - Calcula la superficie total requerida.
        - Verifica que haya superficie suficiente en la plantación.
        - Crea e inserta cada cultivo usando CultivoFactory.

    Args:
        plantacion (Plantacion): Plantación donde se plantarán los cultivos.
        especie (str): Nombre de la especie a plantar.
        cantidad (int): Número de unidades a plantar.

    Raises:
        ValueError: Si la cantidad es <= 0 o si la superficie disponible es insuficiente.
        """
        if cantidad <= 0:
            raise ValueError("La cantidad a plantar debe ser mayor a cero.")

        muestra: Cultivo = CultivoFactory.crear_cultivo(especie)
        superficie_necesaria = muestra.get_superficie() * cantidad

        if superficie_necesaria > plantacion.get_superficie_disponible():
            raise ValueError(
                f"Superficie insuficiente: requiere {superficie_necesaria} m² y hay "
                f"{plantacion.get_superficie_disponible()} m²."
            )

        for _ in range(cantidad):
            cultivo = CultivoFactory.crear_cultivo(especie)
            plantacion.agregar_cultivo(cultivo)

        print(f"Plantados {cantidad} cultivos de tipo {especie}.")

    def regar(self, plantacion: Plantacion) -> None:
        """
        Riega toda la plantación:
          1) Verifica que haya al menos CONSUMO_AGUA_POR_RIEGO litros disponibles.
          2) Consume ese bloque de agua de la plantación.
          3) Cada cultivo absorbe según su Strategy a través del Registry.
          Args:
        plantacion (Plantacion): Plantación a regar.

        Raises:
        ValueError: Si no hay suficiente agua para regar.
        """
        agua_actual = plantacion.get_agua_disponible()
        if agua_actual < CONSUMO_AGUA_POR_RIEGO:
            raise ValueError(
                f"Agua insuficiente para regar. Disponible={agua_actual} L, "
                f"se requieren {CONSUMO_AGUA_POR_RIEGO} L."
            )

        plantacion.set_agua_disponible(agua_actual - CONSUMO_AGUA_POR_RIEGO)

        for cultivo in plantacion.get_cultivos():
            self._registry.absorber_agua(cultivo)

    def fumigar(self, plantacion: Plantacion, plaguicida: str) -> None:
        """
        Fumiga toda la plantación (efecto demostrativo).
        Args:
        plantacion (Plantacion): Plantación a fumigar.
        plaguicida (str): Nombre del plaguicida a aplicar.

        Efecto:
        Imprime mensaje demostrativo de fumigación.
        """
        print(f"Fumigando plantación '{plantacion.get_nombre()}' con: {plaguicida}")

    def mostrar_cultivo(self, cultivo) -> None:
        """
        Muestra los datos específicos del cultivo (Pino/Olivo/Lechuga/Zanahoria).
        Delegamos en CultivoServiceRegistry para evitar isinstance().
        Args:
        cultivo: Instancia de cultivo (Pino, Olivo, Lechuga, Zanahoria).
        """
        self._registry.mostrar_datos(cultivo)

    @staticmethod
    def superficie_ocupada(plantacion: Plantacion) -> float:
        """Devuelve la superficie total ocupada por los cultivos.
        Args:
        plantacion (Plantacion): Plantación a analizar.

        Returns:
        float: Superficie disponible (ya calculada por la entidad Plantacion).
        """
        return sum(c.get_superficie() for c in plantacion.get_cultivos())

    @staticmethod
    def superficie_disponible(plantacion: Plantacion) -> float:
        """Atajo a la disponible que ya calcula la entidad."""
        return plantacion.get_superficie_disponible()

# ==============================================================================
# ARCHIVO 66/67: registro_forestal_service.py
# Directorio: servicios/terrenos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/terrenos/registro_forestal_service.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 67/67: tierra_service.py
# Directorio: servicios/terrenos
# Ruta completa: /home/melina/ParcialMendoza/python_forestacion/servicios/terrenos/tierra_service.py
# ==============================================================================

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


################################################################################
# FIN DEL INTEGRADOR FINAL
# Total de archivos: 67
# Generado: 2025-10-22 08:23:18
################################################################################
