from datetime import date

from python_forestacion.servicios.terrenos.tierra_service import TierraService
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.personal.trabajador_service import TrabajadorService
from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.personal.tarea import Tarea
from python_forestacion.entidades.personal.herramienta import Herramienta

ts = TierraService()
terreno = ts.crear_tierra_con_plantacion(
    id_padron_catastral=99,
    superficie=1000.0,
    domicilio="Los Sauces, Mendoza",
    nombre_plantacion="Finca Personal"
)
plantacion = terreno.get_finca()

ps = PlantacionService()
ps.plantar(plantacion, "Lechuga", 2)

tareas = [
    Tarea(1, date.today(), "Desmalezar"),
    Tarea(2, date.today(), "Abonar"),
    Tarea(3, date.today(), "Marcar surcos"),
]
trab = Trabajador(dni=43888734, nombre="Juan Perez", tareas=tareas)

plantacion.set_trabajadores([trab])

srv = TrabajadorService()
srv.asignar_apto_medico(trab, apto=True, fecha_emision=date.today(), observaciones="OK")

herr = Herramienta(id_herramienta=1, nombre="Pala", certificado_hys=True)
resultado = srv.trabajar(trab, fecha=date.today(), util=herr)

print("\n-- RESULTADO --")
print("Apto:", trab.get_apto_medico().esta_apto())
print("Trabajó:", resultado)
print("Tareas completadas:", sum(1 for t in trab.get_tareas() if t.esta_completada()))


"""
Smoke Test: Ejecución de tareas de un trabajador con apto médico

Propósito:
    Verificar que un trabajador pueda:
      - Recibir apto médico
      - Ejecutar sus tareas del día
      - Marcar las tareas como completadas
      - Utilizar la herramienta correctamente
    Todo sin errores.

Flujo del test:
    1. Crear una Tierra con Plantación asociada.
    2. Plantar cultivos (opcional para este test).
    3. Crear varias tareas programadas para hoy.
    4. Crear un trabajador con esas tareas.
    5. Asignar el trabajador a la plantación.
    6. Asignar apto médico al trabajador.
    7. Ejecutar el método 'trabajar' con una herramienta.
    8. Imprimir los resultados: apto, si trabajó y tareas completadas.

Resultado esperado:
    - El trabajador tiene apto médico.
    - 'trabajar' devuelve True.
    - Todas las tareas del día se marcan como completadas.
    - Se imprime el detalle de ejecución de cada tarea.
"""