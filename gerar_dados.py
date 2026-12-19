import pandas as pd
import numpy as np

np.random.seed(42)
n = 1000

dados = pd.DataFrame({
    'valor_transacao': np.round(np.random.exponential(scale=300, size=n), 2),
    'hora_dia': np.random.randint(0, 24, size=n),
    'distancia_km_usual': np.round(np.random.exponential(scale=15, size=n), 1),
    'tentativas_senha_errada': np.random.choice([0, 1, 2, 3], size=n, p=[0.85, 0.10, 0.03, 0.02]),
    'tipo': np.random.choice(['PIX', 'Cartao_Credito', 'Cartao_Debito'], size=n)
})

dados['fraude'] = np.where(
    ((dados['valor_transacao'] > 1200) & (dados['hora_dia'].isin([0, 1, 2, 3, 4]))) |
    (dados['distancia_km_usual'] > 80) |
    (dados['tentativas_senha_errada'] >= 2),
    1, 0
)

dados.to_csv('transacoes_pagbank.csv', index=False)
print("Base gerada com sucesso!")