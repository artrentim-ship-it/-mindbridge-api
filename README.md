
# MindBridge API

API Flask integrada ao Google Gemini AI para análise clínica automatizada. Esta API recebe texto estruturado de consultas médicas e retorna hipóteses diagnósticas, pontos de atenção, plano de conduta e alertas de farmacovigilância.

## 🚀 Funcionalidades
- Integração com o modelo `gemini-pro` da Google
- Retorno estruturado em JSON
- Pronto para deploy no [Render](https://render.com)

---

## 🧪 Instalação Local

### Pré-requisitos
- Python 3.8+
- Conta no [Google AI Studio](https://ai.google.dev)
- Chave da API do Gemini

### Passos
```bash
# Clone o repositório
git clone https://github.com/seu-usuario/mindbridge-api.git
cd mindbridge-api

# Instale as dependências
pip install -r requirements.txt

# Configure a chave da API
cp .env.example .env
# Edite o arquivo .env e insira sua chave real
```

### Executar localmente
```bash
python app.py
```
A API estará disponível em `http://localhost:5000/analisar`

---

## 🌐 Deploy no Render

1. Crie uma conta em [render.com](https://render.com)
2. Crie um novo **Web Service**
3. Conecte ao seu repositório GitHub
4. Configure:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Environment Variable**: `GOOGLE_GENAI_API_KEY` com sua chave

---

## 📦 Estrutura do Projeto
```
├── app.py              # Código principal da API
├── requirements.txt    # Dependências
├── Procfile            # Comando para deploy no Render
├── .env.example        # Modelo de chave da API
└── README.md           # Documentação
```

---

## 📄 Licença
Este projeto está em versão beta e é destinado ao uso clínico supervisionado. A IA não substitui o julgamento médico.
