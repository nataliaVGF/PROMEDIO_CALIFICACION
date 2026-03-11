from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/promedio', methods=['POST'])
def calcular_promedio():

    datos = request.get_json()

    if not datos:
        return jsonify({"error": "No se enviaron datos"}), 400

    calificaciones = datos.get('calificaciones')
    nombre = datos.get('nombre')

    if not calificaciones:
        return jsonify({"error": "No se enviaron calificaciones"}), 400

    promedio = sum(calificaciones) / len(calificaciones)

    respuesta = {
        "nombre": nombre,
        "promedio": promedio
    }

    return jsonify(respuesta)

if __name__ == '__main__':
    app.run(debug=True)