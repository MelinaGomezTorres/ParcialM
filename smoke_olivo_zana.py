from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService

if __name__ == "__main__":
    plantacion = Plantacion(nombre="OlivoZana", superficie=10000.0, agua=500)
    ps = PlantacionService()

    ps.plantar(plantacion, "Olivo", 2)
    ps.plantar(plantacion, "Zanahoria", 3)

    print("-- ANTES DE REGAR --")
    print(f"Agua disponible: {plantacion.get_agua_disponible()} L")

    ps.regar(plantacion)  

    print("\n-- DESPUÉS DE UN RIEGO --")
    print(f"Agua disponible: {plantacion.get_agua_disponible()} L")

    print("\n-- MOSTRAR DATOS (por tipo) --")
    for c in plantacion.get_cultivos():
        ps.mostrar_cultivo(c)



"""
Smoke Test: Riego de Olivos y Zanahorias

Propósito:
    Verificar que los cultivos plantados absorban agua correctamente según su tipo
    (Olivo con absorción estacional, Zanahoria con absorción constante)
    y que el agua disponible de la plantación se consuma correctamente.

Flujo del test:
    1. Crear una plantación de prueba con superficie y agua inicial.
    2. Plantar 2 Olivos y 3 Zanahorias.
    3. Mostrar agua disponible antes del riego.
    4. Ejecutar un riego.
    5. Mostrar agua disponible después del riego.
    6. Mostrar datos de cada cultivo usando PlantacionService (dispatch por tipo).

Resultado esperado:
    - Cada cultivo debe absorber agua según su estrategia.
    - Agua disponible de la plantación debe disminuir en CONSUMO_AGUA_POR_RIEGO.
    - Los datos mostrados reflejan correctamente la altura y agua de cada cultivo.
"""