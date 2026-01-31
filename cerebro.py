from google import genai
#CLASE ENCARGADA DE MANDAR LA INFORMACION A GEMINIS
class Cerebro:
    def __init__(self):
        pass
    #METODO QUE CONSULTA CON UNA IA PARA TENER EL ANALISIS DE LOS RESULTADOS
    def consultar_gemini(self,prompt, api_key=""):
        print('Consultando analisis a la IA........')
        try:
            client = genai.Client(api_key=api_key)
            
            response = client.models.generate_content(
                model="gemini-3-flash-preview",
                contents=f"Eres un analisador de resultados de metodo vogue de transporte o metodo hungaro de transporte y vas analizar estos resultado que pueden ser de uno o del otro, dame la respuesta en un formato que se vea bien si lo printeo en la consola, y no me hagas preguntas al final de la respuesta , solo concluye con las concluciones{prompt}",
            )
            
            return response.text
        
        except Exception as e:
            return f"Error al consultar la API: {e}"
