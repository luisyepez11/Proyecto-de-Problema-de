from calculo import *
from lectorjson import *
from cerebro import *
from impresora import * 
#CLASE PRICIPAL
class main:

    def __init__(self):
        self.impresora = Impresora()
        self.cerebro = Cerebro()
        self.calculadora = Calculo()
        self.programa()
    #METODO QUE SE ENCARGA DE INICIAR EL PROGRAMA 
    def programa(self):
            bandera = True
            while bandera:
                archivo = LectorJSON()
                nombre = archivo.datos['proyecto']
                moneda = archivo.datos['configuracion']['moneda']
                resultados=''
                print(nombre)
                print(moneda)
                if archivo.datos['escenarios'][0]['tipo_problema']=='transporte':
                    for escenario in archivo.datos['escenarios']:
                        resultado_matriz, resultado_costo, matriz_original,linea = self.calculadora.metodo_vogel(escenario['datos']['oferta'],escenario['datos']['demanda'],escenario['datos']['matriz_costos'], escenario['datos']['origenes'], escenario['datos']['destinos'])
                        resultados+=f'\n{escenario['periodo']}\n{linea}'
                        
                elif archivo.datos['escenarios'][0]['tipo_problema']=='asignacion':
                    for escenario in archivo.datos['escenarios']:
                        indices_filas, indices_cols,linea= self.calculadora.resolver_metodo_hungaro(escenario['datos']['matriz_costos'], escenario['datos']['origenes'], escenario['datos']['destinos'])
                        resultados+=f'\n{escenario['periodo']}\n{linea}'

                analisis = self.cerebro.consultar_gemini(resultados)
                print(analisis)
                resultados+=f'\n{analisis}'
                self.impresora.guardar_en_archivo(resultados)
                print("Salir Precione (s)")
                print("Realizar otro calculo (Cualquier otra tecla)")
                salir = input()
                if salir == 's':
                    bandera = False


Programa = main()
