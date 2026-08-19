import streamlit as st

# barra de navegação entre as páginas
def con_pages():
    pages = {
        "Menu": [
        st.Page("pages/cadastro.py", title = "Cadastrar Corrida"),
        st.Page("pages/estante.py", title = "Histórico de Corridas"),
        st.Page("pages/dashboard.py", title = "Acompanhar Desenvolvimento")
        ]
    }

    # Inicicar navegação
    navegacao = st.navigation(pages)

    # Rodar a página
    navegacao.run()

# chamar função ao final do código
con_pages()


