import numpy as np
#CLASE QUE TE CALCULA TODOS LOS PROCESO DEL PROGRAMA
class Calculo:

    def __init__(self):
        pass
    #CALCULO DE METODO VOGUEL
    def metodo_vogel(self, oferta, demanda, costos, origenes, destinos):
        oferta_arr = np.array(oferta, dtype=float)
        demanda_arr = np.array(demanda, dtype=float)
        costos_arr = np.array(costos, dtype=float)
        
        sum_oferta = np.sum(oferta_arr)
        sum_demanda = np.sum(demanda_arr)

        if sum_oferta > sum_demanda:
            diferencia = sum_oferta - sum_demanda
            col_ficticia = np.zeros((costos_arr.shape[0], 1))
            costos_arr = np.hstack((costos_arr, col_ficticia))
            demanda_arr = np.append(demanda_arr, diferencia)
            destinos.append("Ficticio")
            
        elif sum_demanda > sum_oferta:
        
            diferencia = sum_demanda - sum_oferta
            fila_ficticia = np.zeros((1, costos_arr.shape[1]))
            costos_arr = np.vstack((costos_arr, fila_ficticia))
            oferta_arr = np.append(oferta_arr, diferencia)
            origenes.append("Ficticio")


        num_filas, num_columnas = costos_arr.shape
        asignacion = np.zeros((num_filas, num_columnas))

        filas_activas = list(range(num_filas))
        columnas_activas = list(range(num_columnas))
        
        while filas_activas and columnas_activas:
            penalizaciones_filas = []
            for fila in filas_activas:
                costos_fila = sorted([costos_arr[fila][col_idx] for col_idx in columnas_activas])
                penalizacion = costos_fila[1] - costos_fila[0] if len(costos_fila) > 1 else costos_fila[0]
                penalizaciones_filas.append((penalizacion, fila))

            penalizaciones_columnas = []
            for columna in columnas_activas:
                costos_columna = sorted([costos_arr[fil_idx][columna] for fil_idx in filas_activas])
                penalizacion = costos_columna[1] - costos_columna[0] if len(costos_columna) > 1 else costos_columna[0]
                penalizaciones_columnas.append((penalizacion, columna))
                
            max_pen_fila = max(penalizaciones_filas, key=lambda x: x[0])
            max_pen_columna = max(penalizaciones_columnas, key=lambda x: x[0])
            
            if max_pen_fila[0] >= max_pen_columna[0]:
                fila_elegida = max_pen_fila[1]
                columna_elegida = columnas_activas[np.argmin([costos_arr[fila_elegida][j] for j in columnas_activas])]
            else:
                columna_elegida = max_pen_columna[1]
                fila_elegida = filas_activas[np.argmin([costos_arr[i][columna_elegida] for i in filas_activas])]
                
            cantidad_a_enviar = min(oferta_arr[fila_elegida], demanda_arr[columna_elegida])
            asignacion[fila_elegida, columna_elegida] = cantidad_a_enviar
            
            oferta_arr[fila_elegida] -= cantidad_a_enviar
            demanda_arr[columna_elegida] -= cantidad_a_enviar

            if oferta_arr[fila_elegida] == 0:
                filas_activas.remove(fila_elegida)
            elif demanda_arr[columna_elegida] == 0:
                columnas_activas.remove(columna_elegida)

        costo_total_final = np.sum(asignacion * costos_arr)
        linea = self.mostrar_vogel(asignacion, costo_total_final, costos_arr, origenes, destinos)
        return asignacion, costo_total_final, costos_arr, linea
    #METODO QUE MUESTRA EL PROCEDIMIENTO DEL METODO VOGUEL
    def mostrar_vogel(self, asignacion, costo_total, costos, origenes, destinos):
        linea = ''
        print("\n" + "="*50)
        linea += "\n" + "="*50
        print("       RESULTADOS: MODELO DE TRANSPORTE (VOGEL)")
        linea += "\n       RESULTADOS: MODELO DE TRANSPORTE (VOGEL)\n"
        print("="*50)
        linea += "="*50
        print("\nDESGLOSE DE ENVÍOS:")
        linea += "\nDESGLOSE DE ENVÍOS:"
        for i in range(len(origenes)):
            for j in range(len(destinos)):
                cantidad = asignacion[i, j]
                if cantidad > 0:
                    unitario = costos[i, j]
                    subtotal = cantidad * unitario
                    print(f"  • De [{origenes[i]}] a [{destinos[j]}]")
                    linea += f"\n  • De [{origenes[i]}] a [{destinos[j]}]"
                    print(f"    Cantidad: {cantidad:g} unidades | Costo Unit: {unitario} | Subtotal: {subtotal}")
                    linea += f"\n    Cantidad: {cantidad:g} unidades | Costo Unit: {unitario} | Subtotal: {subtotal}"
        
        print("\nMATRIZ DE ASIGNACIÓN (CANTIDADES):")
        linea += "\nMATRIZ DE ASIGNACIÓN (CANTIDADES):"
        print(asignacion)
        linea += f'\n{asignacion}\n'
        print("="*50 + "\n")
        linea += "="*50 + "\n"
        print(f"COSTO TOTAL DE DISTRIBUCIÓN: {costo_total}")
        linea += f"\nCOSTO TOTAL DE DISTRIBUCIÓN: {costo_total}"
        return linea
    #METODO QUE MUESTRA EL PROCEDIMIENTO DEL METODO HUNGARO
    def mostrar_hungaro(self, resultado, costo, matriz_datos, origenes=None, destinos=None):

        linea = ''
        n = len(matriz_datos)
        
        if origenes is None:
            origenes = [f"Fila {i+1}" for i in range(n)]
        if destinos is None:
            destinos = [f"Columna {j+1}" for j in range(n)]
        
        print("\n" + "="*50)
        linea += "\n" + "="*50
        print("       RESULTADOS: MÉTODO HÚNGARO")
        linea += "\n       RESULTADOS: MÉTODO HÚNGARO"
        print("="*50)
        linea += "\n" + "="*50
        
        print(f"\nMatriz de Costos Original:")
        linea += f"\n\nMatriz de Costos Original:"
        matriz_formateada = np.array2string(np.array(matriz_datos), precision=2, suppress_small=True)
        print(matriz_formateada)
        linea += f"\n{matriz_formateada}"
        
        print("\nASIGNACIONES ÓPTIMAS:")
        linea += "\n\nASIGNACIONES ÓPTIMAS:"
        
        for fila, columna in resultado:
            costo_asignacion = matriz_datos[fila][columna]
            nombre_origen = origenes[fila] if fila < len(origenes) else f"Fila {fila+1}"
            nombre_destino = destinos[columna] if columna < len(destinos) else f"Columna {columna+1}"
            
            print(f"  • {nombre_origen} → {nombre_destino}")
            linea += f"\n  • {nombre_origen} → {nombre_destino}"
            print(f"    Costo: {costo_asignacion}")
            linea += f"\n    Costo: {costo_asignacion}"
        
        print("\n" + "-"*40)
        linea += "\n" + "-"*40
        print(f"\nCOSTO TOTAL MÍNIMO: {costo}")
        linea += f"\n\nCOSTO TOTAL MÍNIMO: {costo}"
        print("="*50)
        linea += "\n" + "="*50
        
        return linea

    def resolver_metodo_hungaro(self, matriz_entrada, origenes, destinos):
        costos = np.array(matriz_entrada, dtype=float)
        num_filas, num_columnas = costos.shape
        
        if num_filas > num_columnas:
            diferencia = num_filas - num_columnas
            columnas_ficticias = np.zeros((num_filas, diferencia))
            costos = np.hstack((costos, columnas_ficticias))
            for i in range(diferencia):
                destinos.append(f"Ficticio {i+1}")
                
        elif num_columnas > num_filas:
            diferencia = num_columnas - num_filas
            filas_ficticias = np.zeros((diferencia, num_columnas))
            costos = np.vstack((costos, filas_ficticias))
            for i in range(diferencia):
                origenes.append(f"Ficticio {i+1}")
        
        matriz_original = costos.copy()
        n = costos.shape[0] 

  
        costos -= costos.min(axis=1)[:, np.newaxis]
        
        costos -= costos.min(axis=0)

        mascara = np.zeros((n, n), dtype=int) 
        filas_cubiertas = np.zeros(n, dtype=bool)
        columnas_cubiertas = np.zeros(n, dtype=bool)
        z0_fila, z0_columna = 0, 0 
        
        for fila in range(n):
            for columna in range(n):
                if costos[fila, columna] == 0 and not filas_cubiertas[fila] and not columnas_cubiertas[columna]:
                    mascara[fila, columna] = 1  
                    filas_cubiertas[fila] = True
                    columnas_cubiertas[columna] = True
        
        filas_cubiertas[:] = False
        columnas_cubiertas[:] = False
        paso = 1
        
        while paso != 'fin':
            if paso == 1:
                for fila in range(n):
                    for columna in range(n):
                        if mascara[fila, columna] == 1:
                            columnas_cubiertas[columna] = True
                
                if np.sum(columnas_cubiertas) >= n:
                    paso = 'fin'
                else:
                    paso = 2

            elif paso == 2:
                encontrado = False
                for fila in range(n):
                    for columna in range(n):
                        if costos[fila, columna] == 0 and not filas_cubiertas[fila] and not columnas_cubiertas[columna]:
                            mascara[fila, columna] = 2 
                            z0_fila, z0_columna = fila, columna
                            encontrado = True
                            break
                    if encontrado: break
                
                if not encontrado:
                    paso = 4 
                else:
                    estrella_en_fila = -1
                    for columna in range(n):
                        if mascara[z0_fila, columna] == 1:
                            estrella_en_fila = columna
                            break
                    
                    if estrella_en_fila != -1:
                        filas_cubiertas[z0_fila] = True
                        columnas_cubiertas[estrella_en_fila] = False
                        paso = 2 
                    else:
                        paso = 3

            elif paso == 3:
                camino = [(z0_fila, z0_columna)]
                while True:
                    fila_estrella = -1
                    columna_actual = camino[-1][1]
                    for fila in range(n):
                        if mascara[fila, columna_actual] == 1:
                            fila_estrella = fila
                            break
                    if fila_estrella == -1: break
                    camino.append((fila_estrella, columna_actual))
                    columna_prima = -1
                    for columna in range(n):
                        if mascara[fila_estrella, columna] == 2:
                            columna_prima = columna
                            break
                    camino.append((fila_estrella, columna_prima))

                for fila, columna in camino:
                    mascara[fila, columna] = 0 if mascara[fila, columna] == 1 else 1
                
                filas_cubiertas[:] = False
                columnas_cubiertas[:] = False
                mascara[mascara == 2] = 0
                paso = 1 
                
            elif paso == 4:
                valor_minimo = np.inf
                temp_costos = costos[np.ix_(~filas_cubiertas, ~columnas_cubiertas)]
                if temp_costos.size > 0:
                    valor_minimo = np.min(temp_costos)

                for fila in range(n):
                    if filas_cubiertas[fila]:
                        costos[fila, :] += valor_minimo
                for columna in range(n):
                    if not columnas_cubiertas[columna]:
                        costos[:, columna] -= valor_minimo
                
                paso = 2

        asignaciones = []
        costo_total = 0
        for fila in range(n):
            for columna in range(n):
                if mascara[fila, columna] == 1:
                    asignaciones.append((fila, columna))
                    costo_total += matriz_original[fila, columna]
        
        asignaciones.sort()
    
        linea = self.mostrar_hungaro(asignaciones, costo_total, matriz_original, origenes, destinos)
        
        return asignaciones, costo_total, linea