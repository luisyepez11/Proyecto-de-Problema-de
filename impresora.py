#CLASE QUE SE ENCARGA DE ESCRIBIR EN UN TXT LOS ANALISIS DE EL PROGRAMA
class Impresora:
    def __init__(self):
        pass
    #METODO QUE SE ENCARGA DE GUARDAR EN EL TXT LA SALIDA
    def guardar_en_archivo(self,contenido):
        try:
            with open('resultados.txt', 'w', encoding='utf-8') as archivo:
                archivo.write(contenido)
            print(f"El contenido se ha guardado en 'resultados.txt'")
        except Exception as e:
            print(f"hubo un error al escribir el archivo: {e}")