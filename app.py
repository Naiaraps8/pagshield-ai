import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from google import genai

st.set_page_config(page_title="PagShield AI", page_icon="🛡️")
st.title("🛡️ PagShield AI — Prevenção a Fraudes & Explicabilidade")
st.write("Simulador de análise de risco em tempo real com IA Generativa.")

@st.cache_data
def treinar_modelo():
    df = pd.read_csv('transacoes_pagbank.csv')
    X = df[['valor_transacao', 'hora_dia', 'distancia_km_usual', 'tentativas_senha_errada']]
    y = df['fraude']
    modelo = RandomForestClassifier(n_estimators=50, random_state=42)
    modelo.fit(X, y)
    return modelo, df

modelo, df = treinar_modelo()

st.sidebar.header("Simular Nova Transação")
chave_padrao = st.secrets.get("GEMINI_API_KEY", "")
api_key = st.sidebar.text_input("Sua Gemini API Key:", value=chave_padrao, type="password")
valor = st.sidebar.number_input("Valor da Transação (R$)", min_value=1.0, value=2500.0)
hora = st.sidebar.slider("Hora do Dia (0h - 23h)", 0, 23, 2)
distancia = st.sidebar.number_input("Distância do local habitual (km)", min_value=0.0, value=120.0)
tentativas = st.sidebar.selectbox("Tentativas de senha incorretas", [0, 1, 2, 3], index=0)

if st.sidebar.button("Analisar Transação"):
    entrada = pd.DataFrame([[valor, hora, distancia, tentativas]], 
                           columns=['valor_transacao', 'hora_dia', 'distancia_km_usual', 'tentativas_senha_errada'])
    
    predicao = modelo.predict(entrada)[0]
    probabilidade = modelo.predict_proba(entrada)[0][1] * 100

    st.subheader("Resultado da Análise de Risco")
    if predicao == 1:
        st.error(f"🚨 ALERTA DE FRAUDE DETECTADO (Risco: {probabilidade:.1f}%)")
    else:
        st.success(f"✅ TRANSAÇÃO APROVADA (Risco: {probabilidade:.1f}%)")

    if api_key:
        with st.spinner("Gerando parecer com IA Generativa..."):
            client = genai.Client(api_key=api_key)
            prompt = f"""
            Você é um especialista em prevenção a fraudes de uma fintech.
            Analise esta transação:
            - Valor: R$ {valor}
            - Horário: {hora}h
            - Distância do local usual do cliente: {distancia} km
            - Tentativas erradas de senha: {tentativas}
            - Classificação do modelo ML: {'FRAUDE' if predicao == 1 else 'LEGÍTIMA'} (Probabilidade de fraude: {probabilidade:.1f}%)

            Gere duas respostas curtas e diretas:
            1. PARECER TÉCNICO (para o analista de risco entender os fatores).
            2. MENSAGEM AO CLIENTE (tom empático e claro para envio via push no app, caso bloqueada, ou confirmação).
            """
            resposta = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
            st.markdown(resposta.text)
    else:
        st.warning("Insira sua Gemini API Key na barra lateral para gerar a explicação inteligente.")
        
    
