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