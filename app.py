import gradio as gr
from transformers import pipeline

# 1. Cargamos pipeline de Hugging Face
# Usamos un modelo de Facebook llamado DETR.
detector = pipeline("object-detection", model="facebook/detr-resnet-50")

# 2. Definimos la funcion que hara el trabajo pesado
def analizar_imagen(imagen):
    # La IA analiza la imagen
    predicciones = detector(imagen)

    # Formateamos el resultado para que sea legible
    resultado_texto = ""
    for pred in predicciones:
        label = pred['label'] # Nombre del objeto detectado
        score = round(pred['score'] * 100, 1) # Confianza en porcentaje
        resultado_texto += f"Detectado: {label} (Confianza: {score}%)\n"

    if resultado_texto == "":
        resultado_texto = "No se detectaron objetos."

    return resultado_texto

# 3. Creamos que la interfaz de usuario con Gradio
# Le decimos: "Quiero una entrada de imagen y una salida de texto"
interfaz = gr.Interface(
    fn=analizar_imagen,
    inputs=gr.Image(type="pil", label="Sube una imagen para analizar"),
    outputs=gr.Textbox(label="Resultados", lines=10),
    title="Detector de Objetos con IA",
    description="Sube una imagen y la IA detectará los objetos presentes en ella.",
)

# 4. Lanzamos la app
if __name__ == "__main__":
    interfaz.launch()