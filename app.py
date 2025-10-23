
from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import json

app = Flask(__name__)
CORS(app)

# Substitua pela sua chave da API Gemini
genai.configure(api_key="SUA_CHAVE_AQUI")

# Inicializa o modelo Gemini
model = genai.GenerativeModel("gemini-pro")

@app.route('/analisar', methods=['POST'])
def analisar():
    dados = request.get_json()
    texto = dados.get('texto', '')

    prompt = f"""
    Analise o seguinte texto clínico e responda em JSON com os seguintes campos:
    - hipoteses: lista de hipóteses diagnósticas diferenciais
    - atencao: lista de pontos de atenção ou lacunas
    - plano: lista de sugestões de conduta
    - seguranca: lista de alertas de farmacovigilância

    Texto:
    {texto}
    """

    response = model.generate_content(prompt)

    try:
        resultado = json.loads(response.text)
    except Exception as e:
        resultado = {"erro": "Falha ao interpretar resposta como JSON", "resposta": response.text}

    return jsonify(resultado)

if __name__ == '__main__':
    app.run(debug=True)
