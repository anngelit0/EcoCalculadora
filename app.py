from flask import Flask, render_template

app = Flask(__name__)

# ---------------------------
# Página de inicio
# ---------------------------
@app.route("/")
def index():
    return render_template("index.html")

# ---------------------------
# Selección de tamaño del hogar
# ---------------------------
@app.route("/home-size")
def home_size():
    return render_template("home.html")

# ---------------------------
# Preguntas (flujo lineal)
# ---------------------------
@app.route("/lamp/<home_size>")
def lamp(home_size):
    return render_template("lamp.html", size=home_size)

@app.route("/appliances/<home_size>/<lamps>")
def appliances(home_size, lamps):
    return render_template("appliances.html", size=home_size, lamps=lamps)

@app.route("/connectors/<home_size>/<lamps>/<appliances>")
def connectors(home_size, lamps, appliances):
    return render_template("connectors.html", size=home_size, lamps=lamps, appliances=appliances)

@app.route("/screentime/<home_size>/<lamps>/<appliances>/<connectors>")
def screentime(home_size, lamps, appliances, connectors):
    return render_template("screentime.html", size=home_size, lamps=lamps, appliances=appliances, connectors=connectors)

# ---------------------------
# Resultados finales
# ---------------------------
@app.route("/results/<home_size>/<lamps>/<appliances>/<connectors>/<screentime>")
def results(home_size, lamps, appliances, connectors, screentime):
    nivel = calcular_impacto(home_size, lamps, appliances, connectors, screentime)
    reflexiones = reflexiones_impacto[nivel]
    return render_template("results.html", nivel=nivel, reflexiones=reflexiones)

# ---------------------------
# Función que calcula impacto global según respuestas
# ---------------------------
def calcular_impacto(home_size, lamps, appliances, connectors, screentime):
    total = int(home_size) + int(lamps) + int(appliances) + int(connectors) + int(screentime)
    
    if total <= 5:
        return "Mínimo"
    elif total <= 8:
        return "Bajo"
    elif total <= 11:
        return "Medio"
    elif total <= 13:
        return "Alto"
    else:
        return "Muy alto"

# ---------------------------
# Reflexiones unificadas según nivel de impacto
# ---------------------------
reflexiones_impacto = {
    "Muy alto": [
        "Tu consumo de energía es muy elevado; considera reducir el uso de todos los aparatos.",
        "Optimiza la iluminación, desconecta equipos en standby y limita el tiempo frente a pantallas para disminuir tu impacto."
    ],
    "Alto": [
        "Tu consumo energético es alto; mejora apagando aparatos que no uses.",
        "Utiliza iluminación eficiente, optimiza electrodomésticos, desconecta equipos en standby y controla el tiempo frente a pantallas."
    ],
    "Medio": [
        "Tu consumo es moderado, pero aún puedes mejorar.",
        "Usa iluminación eficiente, prioriza electrodomésticos eficientes, desconecta algunos equipos y controla el tiempo frente a pantallas."
    ],
    "Bajo": [
        "Tienes un buen control de tu consumo.",
        "Sigue utilizando iluminación eficiente, usa electrodomésticos de manera óptima, desconecta la mayoría de equipos y mantén moderado el tiempo frente a pantallas."
    ],
    "Mínimo": [
        "Excelente, tu consumo energético es mínimo.",
        "Iluminas eficientemente, tus electrodomésticos y conectores están optimizados, casi no hay consumo oculto y el tiempo frente a pantallas es bajo."
    ]
}

# ---------------------------
# Ejecutar la app
# ---------------------------
if __name__ == "__main__":
    app.run(debug=True)