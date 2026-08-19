import streamlit as st
from src.database import conectar_banco

# Configuração da página para ocupar mais espaço na tela
st.set_page_config(page_title="Running Shelf", page_icon="🏃‍♂️", layout="wide")

st.title("🏃‍♂️ Running Shelf")

# Criando as abas
aba_estante, aba_cadastro = st.tabs(["🏆 Minha Estante", "➕ Cadastrar Nova Corrida"])

# ==========================================
# ABA 1: A ESTANTE VISUAL
# ==========================================
with aba_estante:
    st.subheader("Minhas Conquistas")
    
    conn = conectar_banco()
    if conn:
        cursor = conn.cursor()
        # Busca as corridas ordenando da mais recente para a mais antiga
        cursor.execute("SELECT nome_prova, data_corrida, distancia_km, pace_medio FROM tb_corridas ORDER BY data_corrida DESC")
        corridas = cursor.fetchall()
        cursor.close()
        conn.close()

        if not corridas:
            st.info("Nenhuma corrida cadastrada ainda. Vá para a aba de cadastro!")
        else:
            # Cria uma grade com 3 colunas para distribuir os cards
            colunas = st.columns(3)
            
            for index, corrida in enumerate(corridas):
                nome, data, dist, pace = corrida
                
                # O index % 3 garante que os cards sejam distribuídos sequencialmente nas 3 colunas
                col_atual = colunas[index % 3]
                
                with col_atual:
                    # Desenhando o Card com Markdown e HTML básico
                    st.markdown(f"""
                    <div style="border:1px solid #e2e8f0; border-radius:10px; padding:15px; margin-bottom:15px; text-align:center; background-color:#f8fafc; box-shadow: 2px 2px 5px rgba(0,0,0,0.05);">
                        <h4 style="margin-top:0; color:#0f172a;">🏅 {nome}</h4>
                        <h2 style="margin:10px 0; color:#2563eb;">{dist} KM</h2>
                        <p style="margin:0; color:#64748b; font-size:14px;">
                            <strong>Pace:</strong> {pace} | <strong>Data:</strong> {data.strftime('%d/%m/%Y')}
                        </p>
                    </div>
                    """, unsafe_allow_html=True)

# ==========================================
# ABA 2: FORMULÁRIO DE CADASTRO
# ==========================================
with aba_cadastro:
    st.subheader("Adicionar Conquista")
    
    with st.form("form_nova_corrida", clear_on_submit=True):
        nome_prova = st.text_input("Nome da Prova")
        data_corrida = st.date_input("Data da Corrida")
        distancia_km = st.number_input("Distância (KM)", min_value=0.0, format="%.2f")
        
        col1, col2 = st.columns(2)
        with col1:
            tempo_total = st.text_input("Tempo Total (ex: 00:55:00)")
        with col2:
            pace_medio = st.text_input("Pace Médio (ex: 05:30)")
            
        companhias = st.text_input("Companhias (ex: Sozinho, Namorada, Amigos)")
        
        submit_button = st.form_submit_button("Salvar Corrida")

    if submit_button:
        if nome_prova and distancia_km > 0:
            conn_insert = conectar_banco()
            if conn_insert:
                try:
                    cursor = conn_insert.cursor()
                    query = """
                    INSERT INTO tb_corridas (nome_prova, data_corrida, distancia_km, tempo_total, pace_medio, companhias)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """
                    cursor.execute(query, (nome_prova, data_corrida, distancia_km, tempo_total, pace_medio, companhias))
                    conn_insert.commit()
                    cursor.close()
                    conn_insert.close()
                    st.success("Corrida cadastrada com sucesso na sua estante!")
                    st.rerun() # Atualiza a página para o novo card aparecer na estante imediatamente
                except Exception as e:
                    st.error(f"Erro ao salvar no banco de dados: {e}")
        else:
            st.warning("Por favor, preencha pelo menos o Nome da Prova e a Distância para salvar.")