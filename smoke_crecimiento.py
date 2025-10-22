from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService

ps = PlantacionService()
plantacion = Plantacion(nombre="Demo", superficie=1000.0, agua=500)

ps.plantar(plantacion, "Pino", 2)

print("\n-- ALTURAS INICIALES --")
for c in plantacion.get_cultivos():
    if c.__class__.__name__ == "Pino":
        print(f"Pino altura={c.get_altura():.2f} m, agua={c.get_agua()} L")

ps.regar(plantacion)
ps.regar(plantacion)

print("\n-- ALTURAS LUEGO DE 2 RIEGOS --")
for c in plantacion.get_cultivos():
    if c.__class__.__name__ == "Pino":
        print(f"Pino altura={c.get_altura():.2f} m, agua={c.get_agua()} L")



"""
Smoke Test: Riego y crecimiento de Pinos

Propósito:
    Verificar que los Pinos plantados en una Plantación absorban agua correctamente
    usando la estrategia estacional y que crezcan en altura después de cada riego.

Flujo del test:
    1. Crear una Plantación de prueba con superficie y agua inicial.
    2. Plantar 2 Pinos usando PlantacionService.
    3. Mostrar alturas iniciales y agua de los Pinos.
    4. Regar la plantación 2 veces.
    5. Mostrar alturas y agua después de los riegos.

Resultado esperado:
    - Cada Pino debe incrementar su altura tras cada riego.
    - El agua almacenada por cada Pino debe aumentar según la estrategia.
"""