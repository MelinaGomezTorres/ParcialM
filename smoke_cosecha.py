from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.servicios.terrenos.tierra_service import TierraService
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.negocio.fincas_service import FincasService
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.pino import Pino

ts = TierraService()
terreno = ts.crear_tierra_con_plantacion(1, 10000.0, "Agrelo, Mendoza", "Finca del Madero")
plantacion = terreno.get_finca()

ps = PlantacionService()
ps.plantar(plantacion, "Pino", 2)
ps.plantar(plantacion, "Lechuga", 3)

registro = RegistroForestal(1, terreno, plantacion, "Juan Perez", 50309233.55)
fs = FincasService()
fs.add_finca(registro)

caja_lechugas = fs.cosechar_yempaquetar(Lechuga)
caja_lechugas.mostrar_contenido_caja()

caja_pinos = fs.cosechar_yempaquetar(Pino)
caja_pinos.mostrar_contenido_caja()



"""
Smoke Test: Plantación, cosecha y empaquetado

Propósito:
    Verificar el flujo básico de creación de tierras, plantación de cultivos,
    registro forestal y cosecha empaquetada usando los servicios.

Flujo del test:
    1. Crear una Tierra con Plantación asociada.
    2. Plantar Pinos y Lechugas en la plantación.
    3. Registrar la finca en FincasService.
    4. Cosechar y empaquetar Lechugas y Pinos.
    5. Mostrar el contenido de los paquetes.

Resultado esperado:
    - No deben ocurrir errores en la creación, plantación, registro o cosecha.
    - Los paquetes deben reflejar correctamente la cantidad de cultivos cosechados.
"""