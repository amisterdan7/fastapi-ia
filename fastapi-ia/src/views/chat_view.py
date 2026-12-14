import streamlit as st

from src.drivers.ollama_driver import OllamaDriver


def render_title() -> None:
    """Componente: título do chat."""
    st.title("Chat Mister")


def render_messages() -> None:
    """Componente: área de exibição de mensagens (usuário seguido da resposta da LLM)."""
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


def render_prompt_form() -> tuple[str, bool]:
    """Componente: campo de texto para o prompt + botão de confirmação de envio."""
    with st.form(key="prompt_form", clear_on_submit=True):
        prompt = st.text_area("Digite seu prompt", placeholder="Escreva sua mensagem aqui...")
        submitted = st.form_submit_button("Enviar")
    return prompt, submitted


def handle_submit(prompt: str) -> None:
    """Regra: registra o prompt, consulta o orquestrador via driver e registra a resposta."""
    # Regra: ignora prompts vazios
    if not prompt.strip():
        st.warning("Digite um prompt antes de enviar.")
        return

    # Regra: adiciona a mensagem do usuário ao histórico
    st.session_state.messages.append({"role": "user", "content": prompt})

    # CORREÇÃO: o orquestrador espera uma string em "user_prompt",
    # então enviamos apenas o texto do prompt atual, não a lista de mensagens
    with st.spinner("Aguardando resposta da LLM..."):
        answer = OllamaDriver().send_prompt(prompt)

    # Regra: adiciona a resposta da LLM ao histórico
    st.session_state.messages.append({"role": "assistant", "content": answer})


def render_chat() -> None:
    """Composição da tela: título, formulário, processamento e mensagens."""
    render_title()
    prompt, submitted = render_prompt_form()

    # Regra: processa o envio antes de renderizar as mensagens para exibir a resposta imediatamente
    if submitted:
        handle_submit(prompt)

    render_messages()