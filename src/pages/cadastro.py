import streamlit as st
from database import conectar_banco

st.set_page_config(page_title="Cadastrar Nova Corrida", layout="wide")

with st.form("form_nova_corrida", clear_on_submit=True):
    nome_prova = st.text_input("Prova Realizada")
    data_prova = st.date_input("Data da Corrida")
    distancia_prova = st.number_input("Distância Percorrida (KM)", min_value=None, format="%.0f" )

    col1, col2 = st.columns(2)
    with col1:
        tempo_total = st.text_input("Tempo Líquido")
    with col2:
        pace_medio = st.text_input("Pace Médio")

    submit_button = st.form_submit_button("Salvar Corrida")

if submit_button:
    if nome_prova and distancia_prova > 0:
        conn_insert = conectar_banco()
        if conn_insert:
            try:
                cursor = conn_insert.cursor()
                query = """
                INSERT INTO tb_corridas (nome_prova, data_corrida, distancia_km, tempo_total, pace_medio)
                VALUES (%s, %s, %s, %s, %s)   
                """
                cursor.execute(query,(nome_prova, data_prova, distancia_prova, tempo_total, pace_medio))
                conn_insert.commit()
                cursor.close()
                st.success("Corrida Cadastrada")
                st.rerun
            except Exception as e:
                st.error(f"Erro ao cadastrar corrida: {e}")
    else:
        st.warning("Por favor preencha todos os campos antes de enviar")