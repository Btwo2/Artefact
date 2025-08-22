import os
import sys
import numexpr as ne
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent

from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTextEdit
)
from PyQt5.QtCore import Qt

class ChatBotUI(QWidget):

    def __init__(self):

        # Load passkey
        load_dotenv()
        self.groq_api_key = os.getenv("GROQ_API_KEY")

        super().__init__()
        self.setWindowTitle("Paid Version 0.0.000")
        self.setGeometry(300, 150, 600, 600)
        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: #FFFFFF;
                font-family: 'Fixedsys';
            }
            QLabel {
                font-family: 'Fixedsys';
                font-size: 16px;
                color: #00FF00;
                font-weight: bold;
            }
            QLineEdit {
                font-size: 16px;
                padding: 12px;
                border: 1px solid #444;
                border-radius: 10px;
                background-color: #1E1E1E;
                color: #FFFFFF;
                font-family: 'Fixedsys';
            }
            QTextEdit {
                background-color: #1E1E1E;
                border-radius: 10px;
                padding: 10px;
                font-size: 15px;
                color: #CCCCCC;
                font-family: 'Fixedsys';
            }
            QPushButton {
                background-color: #00C853;
                color: white;
                padding: 12px;
                border-radius: 10px;
                font-size: 14px;
                min-width: 100px;
                font-family: 'Fixedsys';
            }
            QPushButton:hover {
                background-color: #00E676;
            }
        """)


        self.init_ui()

    # Initialize UI components
    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(10)

        # Chat display area
        self.chat_history = QTextEdit()
        self.chat_history.setReadOnly(True)
        self.chat_history.setAlignment(Qt.AlignTop)

        # Input layout (horizontal)
        input_layout = QHBoxLayout()
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Digite sua mensagem...")
        self.send_button = QPushButton("Enviar")
        self.send_button.clicked.connect(self.send_message)
        self.input_field.returnPressed.connect(self.send_message)


        input_layout.addWidget(self.input_field)
        input_layout.addWidget(self.send_button)

        label_layout = QLabel("🤖 Ch4t-0-Bô:")
        label_layout.setAlignment(Qt.AlignCenter)
        layout.addWidget(label_layout)
        layout.addWidget(self.chat_history)
        layout.addLayout(input_layout)

        self.setLayout(layout)

    # Send user message
    def send_message(self):
        user_msg = self.input_field.text().strip()
        if not user_msg:
            return

        # Add user message to history
        self.chat_history.append(f"<b>Você:</b> {user_msg}")
        self.input_field.clear()

        QApplication.processEvents()

        # Simulate response (you can integrate with Groq/Langchain here)
        bot_response = self.get_response(user_msg)

        # Update history
        self.chat_history.append(f"<b>Ch4to:</b> {bot_response}\n")

    # Define calculator tool
    def calculator(self, expression: str) -> str:
        """
        Evaluates mathematical expressions
        Returns the result
        """
        self.chat_history.append(f"<b style='color:#00FF00;'>Usando calculadora:</b> {expression}")
        try:
            result = ne.evaluate(expression)
            return str(result.item() if hasattr(result, "item") else result)
        except Exception as e:
            return f"Erro ao calcular: {e}"

    # Get response from AI model
    def get_response(self, user_input):

        if not self.groq_api_key:
            raise ValueError("⚠️ Defina sua chave da Groq em GROQ_API_KEY no .env")
        
        # Initialize Groq model
        llm = ChatGroq(api_key=self.groq_api_key, model="llama3-8b-8192", temperature=0 )

        # Create agent
        agent = create_react_agent(
            model=llm,
            tools=[self.calculator],
            prompt=(
                "Você é um assistente útil que responde somente em português.\n"
                "Use apenas a ferramenta 'calculator' para cálculos matemáticos explícitos.\n"
                "Para outras perguntas, responda diretamente sem usar ferramentas."
            )
        )

        res1 = agent.invoke({"messages": [{"role": "user", "content": user_input}]}
        )

        return res1["messages"][-1].content


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setAttribute(Qt.AA_EnableHighDpiScaling)

    window = ChatBotUI()
    window.show()

    sys.exit(app.exec_())
