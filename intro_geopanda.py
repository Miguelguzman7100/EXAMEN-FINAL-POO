import geopandas as gpd 

from cargar_archivo import cargar_archivo
from mostrar_info import mostrar_info
from mostrar_mapa import mostrar_mapa
from mostrar_datos import mostrar_datos
import matplotlib.pyplot as plt




my_gdf = cargar_archivo("barriolegalizado.json")


#Mostrar mas informacion del geodataframe

mostrar_info (my_gdf)

#crear una funcion para mostrar el mapa de la geoserie del geodataframe
mostrar_mapa(my_gdf)


#Trabajar con datos del geodataframe
mostrar_datos(my_gdf)