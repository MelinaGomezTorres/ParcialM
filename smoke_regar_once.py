from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService

if __name__ == "__main__":
    plantacion = Plantacion(nombre="Finca Demo", superficie=10000.0, agua=500)
    ps = PlantacionService()

    ps.plantar(plantacion, "Pino", 2)
    ps.plantar(plantacion, "Lechuga", 3)

    print("\n-- ANTES DE REGAR --")
    print(f"Agua disponible: {plantacion.get_agua_disponible()} L")

    ps.regar(plantacion)
    print("\n-- DESPUES DE REGAR 1 VEZ --")
    print(f"Agua disponible: {plantacion.get_agua_disponible()} L")

    ps.regar(plantacion)
    print("\n-- DESPUES DE REGAR 2 VECES --")
    print(f"Agua disponible: {plantacion.get_agua_disponible()} L")

    print("\n-- RESUMEN CULTIVOS --")
    for c in plantacion.get_cultivos():
        print(f"- {type(c).__name__}: agua={c.get_agua()}L, sup={c.get_superficie()}m2")


"""
Smoke Test: Plantar y regar cultivos en una plantación

Propósito:
    Verificar que los cultivos puedan:
      - Ser plantados correctamente usando PlantacionService.
      - Absorber agua al regar según su estrategia (Strategy + Registry).
      - Actualizar el agua disponible de la plantación.
      - Mostrar información resumida de cada cultivo.

Flujo del test:
    1. Crear una Plantación con superficie y agua inicial.
    2. Plantar 2 Pinos y 3 Lechugas.
    3. Imprimir agua disponible antes de regar.
    4. Regar la plantación dos veces.
    5. Imprimir agua disponible después de cada riego.
    6. Mostrar resumen de cultivos (agua absorbida y superficie).

Resultado esperado:
    - Agua de la plantación disminuye según CONSUMO_AGUA_POR_RIEGO por riego.
    - Cada cultivo incrementa su agua absorbida según su estrategia.
    - No se producen errores durante la plantación o riego.
    - Se puede mostrar correctamente el resumen de los cultivos.
"""