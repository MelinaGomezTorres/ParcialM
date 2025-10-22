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
