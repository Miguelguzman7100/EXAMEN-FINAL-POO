def mostrar_datos(gdf, localidad= None):

    columnas=["NOMBRE","CODIGO_LOCALIDAD"]

    if localidad:
        datos_filtrados = gdf[gdf["CODIGO_LOCALIDAD"] == localidad]
        
        nombre_archivo = f"barrios_localidad_{localidad}.csv"
        datos_filtrados[columnas].to_csv(nombre_archivo, index=False)
        print(f"Archivo generado: {nombre_archivo}")

    else:
        nombre_archivo = "todos_los_barrios.csv"
        gdf[columnas].to_csv(nombre_archivo, index=False)
        print(f"Archivo generado con TODOS los datos: {nombre_archivo}")




#si el usuario indica el nombre de la localidad cuando llama a la funcion se debe generar un archivo CSV con solo los barrios de la localidad definida
#Si no especifica la localidad entonces se genera un archivo CSV de todas las localidades 