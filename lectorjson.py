import json
import os
#CLASE ENCARGADA DE LEER LOS JSON
class LectorJSON:
    def __init__(self):
        nombre = self.menu_archivos()
        if not nombre:
            raise FileNotFoundError("No se seleccionó ningún archivo válido.")
            
        try:
            with open(nombre, 'r', encoding='utf-8') as f:
                self.datos = json.load(f)
        except json.JSONDecodeError:
            print(f"Error: El archivo '{nombre}' no tiene un formato JSON válido.")
            raise
        except Exception as e:
            print(f"Error inesperado al abrir el archivo: {e}")
            raise
    #MENU PARA ESCOJER QUE ARCHIVO A ABRIR
    def menu_archivos(self):
        archivos_disponibles = self.listar_archivos_json()
        
        if not archivos_disponibles:
            print("\n[!] No se encontraron archivos JSON en la carpeta actual.")
            return None

        while True:
            print("\n" + "="*35)
            print("   ARCHIVOS JSON DISPONIBLES")
            print("="*35)
            for i, archivo in enumerate(archivos_disponibles):
                print(f"{i + 1}. {archivo}")
            print("="*35)

            try:
                entrada = input("\nSelecciona el número del archivo: ")

                
                seleccion_idx = int(entrada) - 1
                
                if 0 <= seleccion_idx < len(archivos_disponibles):
                    return archivos_disponibles[seleccion_idx]
                else:
                    print(f"Error: Por favor, elige un número entre 1 y {len(archivos_disponibles)}.")
            
            except ValueError:
                print("Error: Entrada no válida. Por favor, ingresa un número entero.")
    #Lista de los archivos que podemos abrir
    def listar_archivos_json(self):
        return [f for f in os.listdir('.') if f.endswith('.json')]