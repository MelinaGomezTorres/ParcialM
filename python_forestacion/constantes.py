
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