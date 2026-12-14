import os
import sys

# Setup: adiciona a RAIZ do projeto (pasta que contém "src") ao path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import streamlit as st

from src.views.chat_view import render_chat

def setup_page() -> None:
    """Setup da configuração da página (deve ser a primeira chamada Streamlit)."""
    st.set_page_config(page_title="Chat Mister", page_icon="🚀", layout="centered")

def setup_session_state() -> None:
    """Setup do estado da sessão: histórico de mensagens do chat."""
    if "messages" not in st.session_state:
        st.session_state.messages = []

def main() -> None:
    """Inicialização da aplicação."""
    setup_page()
    setup_session_state()
    render_chat()

if __name__ == "__main__":
    main()