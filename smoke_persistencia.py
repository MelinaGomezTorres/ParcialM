from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.servicios.terrenos.tierra_service import TierraService
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.terrenos.registro_forestal_service import RegistroForestalService

tierra_service = TierraService()
terreno = tierra_service.crear_tierra_con_plantacion(
    id_padron_catastral=1,
    superficie=10000.0,
    domicilio="Agrelo, Mendoza",
    nombre_plantacion="Finca del Madero"
)

plantacion = terreno.get_finca()

ps = PlantacionService()
ps.plantar(plantacion, "Pino", 2)
ps.plantar(plantacion, "Lechuga", 3)

registro = RegistroForestal(
    id_padron=1,
    tierra=terreno,
    plantacion=plantacion,
    propietario="Juan Perez",
    avaluo=50309233.55
)

rs = RegistroForestalService()
rs.persistir(registro)

registro2 = RegistroForestalService.leer_registro("Juan Perez")

rs.mostrar_datos(registro2)




"""
Smoke Test: Persistencia y lectura de Registro Forestal

Propósito:
    Verificar que un registro forestal pueda persistirse correctamente en disco,
    recuperarse mediante lectura y mostrar sus datos sin errores.

Flujo del test:
    1. Crear una Tierra con Plantación asociada.
    2. Plantar Pinos y Lechugas en la plantación.
    3. Crear un RegistroForestal con la tierra, plantación, propietario y avaluo.
    4. Persistir el registro en disco usando RegistroForestalService.
    5. Leer el registro desde disco.
    6. Mostrar los datos del registro recuperado.

Resultado esperado:
    - El registro se persiste sin lanzar excepciones.
    - La lectura devuelve un registro idéntico al original.
    - Los datos mostrados coinciden con los valores establecidos al crear el registro.
"""