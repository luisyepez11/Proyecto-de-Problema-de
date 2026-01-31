import numpy
import pandas as pd
class Lector:
    def __init__(self,nombre='prueba'):
        self.nombre = nombre
        self.archivo = pd.read_excel(f"prueba.xlsx")
        self.matriz_costos, self.oferta, self.demanda = self.extraer_datos_transporte()

    def extraer_datos_transporte(self):
        oferta = self.archivo.iloc[:-1, -1].values
        demanda = self.archivo.iloc[-1, 1:-1].values
        matriz_costos = self.archivo.iloc[:-1, 1:-1].values
        return matriz_costos, oferta, demanda


lector = Lector()