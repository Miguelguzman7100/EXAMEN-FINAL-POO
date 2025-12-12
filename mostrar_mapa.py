import matplotlib.pyplot as plt



def mostrar_mapa(gdf):

    gdf.plot(figsize=(10, 10),
             edgecolor='black', 
             linewidth=0.5,
             color='lightblue' 
             )
    plt.title("Mapa de Barrios Legalizados")
    plt.xlabel("Longitud")
    plt.ylabel("Latitud")
    plt.grid(True)
    plt.show()


    #TO DO: Mostrar el mapa de la geoserie del geodataframe usando Matplotlib
    #EXAMEN  crear el codigo fuente para mostrar el mapa 




    return True 