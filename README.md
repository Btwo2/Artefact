# CH4t0Bô 🤖

Uma aplicação de assistente de IA com interface PyQt5 integrada a LLMs da Groq usando LangChain e LangGraph. O assistente pode responder perguntas de contexto geral e usar a ferramenta calculator se e somente se identificar um contexto matemático.

![alt text](<LangChain AI Assistant with a Calculator.png>)


## Requisitos

- Python **3.13.7** (recomenda-se uso de virtualenv)
- Conta na [Groq](https://console.groq.com) com chave de API
- Sistema operacional compatível com Qt (Windows, Linux ou macOS)


## Instalação em ambiente isolado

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

## Configuração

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

## Execução

```bash
python test.py
```

## Funcionalidades

- **Interface gráfica moderna** com tema dark usando PyQt5
- **Chat em tempo real** com assistente de IA
- **Ferramenta calculadora integrada** para operações matemáticas
- **Processamento de linguagem natural** em português
- **Indicadores visuais** quando ferramentas são utilizadas

## Como usar

1. Execute a aplicação
2. Digite sua mensagem no campo de entrada
3. Pressione Enter ou clique em "Enviar"
4. Para cálculos matemáticos, o assistente automaticamente usará a calculadora
5. Exemplo: "Quanto é 15 * 23?" → calculadora será ativada

## Estrutura do código

```
├── test.py              # Arquivo principal da aplicação
├── .env                 # Variáveis de ambiente (não incluído no git)
├── requirements.txt     # Dependências Python
└── README.md           # Este arquivo
```

# Lógica de Implementação

Inicialmente, foi implementado uma função capaz de identificar perguntas com contexto matemático utilizando um limiar de decisão baseado em uma estrutura simples de if/else. Esse limiar atuava como um filtro inicial, verificando a presença de certos termos-chave via regex — especialmente radicais que sugeriam operações matemáticas, como "soma", "multiplica", "divide", entre outros — por meio de tabelas específicas de palavras.

Para interpretar corretamente números escritos em palavras, foram utilizadas funções do tipo text2num, que convertiam sequências textuais numéricas em valores numéricos reais. Dessa forma, o assistente conseguia reconhecer frases como "dois mais três" e traduzi-las para uma forma computável, facilitando a análise e o processamento das perguntas com contexto matemático.

Nesse ponto, ao ponderar melhor as possibilidade e complexidade, foi pensada uma alternativa mais robusta e escalável. 

Foram estudadas e implementadas as frameworks LangChain e LangGraph para orquestrar a utilização condicional da ferramenta de cálculo. Com essa integração, o assistente passou a decidir dinamicamente quando acionar a ferramenta de cálculo, otimizando recursos e melhorando a experiência do usuário. Essa abordagem modular e baseada em fluxos permitiu uma maior flexibilidade, consolidando uma solução eficaz para o processamento de perguntas matemáticas dentro do assistente. Ao compreender variações linguísticas e estruturas numéricas mais elaboradas, o processamento das perguntas matemáticas se tornou mais eficiente e preciso.

Adicionalmente, foi implementada uma interface gráfica utilizando PyQt5, permitindo uma interação mais intuitiva e acessível, além de facilitar a visualização dos resultados e do comportamento do assistente em tempo real. Essa abordagem modular, com fluxos condicionais e interface amigável, consolidou uma solução robusta e escalável para o tratamento de perguntas matemáticas.

Com mais tempo de desenvolvimento, seria possível investir na elaboração de testes automatizados para validar a precisão da detecção de contextos matemáticos, a acurácia das respostas, o uso correto da ferramenta e a estabilidade geral do sistema. Testes unitários e de integração permitiriam maior confiança nas decisões tomadas pelo assistente, além de oferecer uma base sólida para futuras melhorias. A adição de logs estruturados e tratamento de exceções mais refinado também ajudariam a garantir um desempenho mais consistente em cenários reais de uso. 