# importação das bibliotecas
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# configuração da página
st.set_page_config(
    page_title="Sistema do Autoforno",
    layout="wide"
)

# criação do menu lateral
st.sidebar.title("Menu")

pagina = st.sidebar.radio(
    "Escolha uma página:",
    ["Página Inicial", "Relatório do Autoforno"]
)

# espaço do logotipo
st.sidebar.markdown("---")
st.sidebar.image("logo.png.png", width=200)

# página inicial
if pagina == "Página Inicial":

    st.title("Sistema de Monitoramento do Autoforno")

    st.write("""
    Esta é a tela inicial do sistema desenvolvido para demonstrar
    ao cliente a visualização dos dados do funcionamento de um autoforno.
    """)

    st.write("""
    O objetivo desta versão é apresentar uma interface simples,
    contendo menu lateral, botão, tabela e gráfico fictício.
    """)

    # botão de teste
    if st.button("Testar interação"):
        st.success("Botão clicado com sucesso!")

# página do relatório
elif pagina == "Relatório do Autoforno":

    st.title("Relatório Fictício do Autoforno")

    # dados fictícios
    dados = {
        "Horário": ["08:00", "10:00", "12:00", "14:00"],
        "Temperatura (°C)": [300, 350, 400, 380],
        "Status": ["Normal", "Normal", "Alerta", "Normal"]
    }

    # criação da tabela
    tabela = pd.DataFrame(dados)

    st.subheader("Tabela de Funcionamento")
    st.dataframe(tabela)

    # criação do gráfico
    st.subheader("Gráfico de Temperatura")

    fig, ax = plt.subplots()

    ax.plot(
        tabela["Horário"],
        tabela["Temperatura (°C)"],
        marker="o"
    )

    ax.set_xlabel("Horário")
    ax.set_ylabel("Temperatura (°C)")
    ax.set_title("Temperatura do Autoforno")

    st.pyplot(fig)