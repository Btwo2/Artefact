# CH4t0Bô 🤖

Uma aplicação de assistente de IA com interface PyQt5 integrada a LLMs da Groq usando LangChain e LangGraph. O assistente pode responder perguntas de contexto geral e usar a ferramenta calculator se e somente se identificar um contexto matemático.

![alt text](<LangChain AI Assistant with a Calculator.png>)


## 📦 Requisitos

- Python **3.13.7** (recomenda-se uso de virtualenv)
- Conta na [Groq](https://console.groq.com) com chave de API
- Sistema operacional compatível com Qt (Windows, Linux ou macOS)


## 🧪 Instalação em ambiente isolado

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/CH4t0Bo.git
cd CH4t0Bo

# Crie um ambiente virtual (Windows)
python -m venv .venv
.venv\Scripts\activate

# Linux/macOS
python -m venv .venv
source .venv/bin/activate

# Instale as dependências
pip install -r requirements.txt
```

## ⚙️ Configuração

1. **Obtenha sua chave API da Groq:**
   - Acesse [console.groq.com](https://console.groq.com)
   - Crie uma conta ou faça login
   - Gere uma nova API key

2. **Configure as variáveis de ambiente:**
   - Crie um arquivo `.env` na raiz do projeto
   - Adicione sua chave da Groq:
   ```env
   GROQ_API_KEY="sua_chave_api_aqui"
   ```

## 🚀 Execução

```bash
python test.py
```

## 📋 Funcionalidades

- **Interface gráfica moderna** com tema dark usando PyQt5
- **Chat em tempo real** com assistente de IA
- **Ferramenta calculadora integrada** para operações matemáticas
- **Processamento de linguagem natural** em português
- **Indicadores visuais** quando ferramentas são utilizadas

## 📖 Como usar

1. Execute a aplicação
2. Digite sua mensagem no campo de entrada
3. Pressione Enter ou clique em "Enviar"
4. Para cálculos matemáticos, o assistente automaticamente usará a calculadora
5. Exemplo: "Quanto é 15 * 23?" → calculadora será ativada

## 🛠️ Estrutura do código

```
├── test.py              # Arquivo principal da aplicação
├── .env                 # Variáveis de ambiente (não incluído no git)
├── requirements.txt     # Dependências Python
└── README.md           # Este arquivo
```