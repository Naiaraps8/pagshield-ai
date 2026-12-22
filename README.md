# PagShield AI — Prevenção a Fraudes em PIX e Cartão
🔗 **Aplicação online:** https://pagshield-ai.streamlit.app

> **Nota:** Por estar hospedado em servidor gratuito, o aplicativo entra em modo de hibernação após alguns dias sem acessos. Caso apareça a tela *"Zzzz"*, basta clicar no botão azul **"Yes, get this app back up!"** e aguardar cerca de 30 segundos para iniciar o servidor.

Protótipo interativo de análise de risco para transações de **PIX**, **Cartão de Crédito** e **Cartão de Débito** que separa a decisão numérica (Machine Learning com `scikit-learn`) da camada de explicabilidade em linguagem natural (API do Google Gemini via `google-genai`), publicado em interface web com `Streamlit`.

## Problema que o projeto resolve
Em meios de pagamento e contas digitais, bloquear ou liberar uma transação exige resposta rápida, mas um alerta seco não ajuda quem analisa o caso nem tranquiliza o cliente. O **PagShield AI** demonstra um fluxo ponta a ponta em que:

1. Um modelo em `scikit-learn` classifica a transação como legítima ou suspeita de fraude a partir de variáveis comportamentais.
2. A API do Gemini (`gemini-3.5-flash-lite`) transforma o resultado em duas saídas curtas:
   - **Parecer técnico** para o analista de risco revisar os fatores envolvidos.
   - **Mensagem empática** pronta para envio via push ao cliente.

## Estrutura do repositório
- `gerar_dados.py`: gera a base sintética `transacoes_pagbank.csv` com 1.000 transações (`valor_transacao`, `hora_dia`, `distancia_km_usual`, `tentativas_senha_errada`, `tipo` e `fraude`).
- `transacoes_pagbank.csv`: base fictícia pré-gerada usada pelo aplicativo (sem dados reais ou pessoais).
- `app.py`: interface em Streamlit que carrega os dados, executa a classificação e aciona a API do Gemini quando a chave é informada na barra lateral.
- `requirements.txt`: dependências Python para execução local e publicação em nuvem.

## Como executar localmente
```bash
pip install -r requirements.txt
streamlit run app.py
```

No Windows, caso o comando `streamlit` não esteja no `PATH`, use:

```powershell
py -m streamlit run app.py
```

Depois que o navegador abrir, informe sua chave gratuita do Google AI Studio no campo **Sua Gemini API Key** na barra lateral, pressione **Enter** e execute a simulação. A chave nunca fica salva no código nem no repositório.

## Limitações e próximos passos
- **Dados sintéticos:** a base atual tem 1.000 registros criados por regras determinísticas (valor alto de madrugada, distância acima de 80 km ou 2 ou mais erros de senha), então o classificador tende a reproduzir essas fronteiras.
- **Evolução prevista:** validar o pipeline em bases públicas desbalanceadas com foco em *recall* e *precisão* (equilibrando fraude evitada e falsos positivos), adicionar consultas SQL para análise histórica por faixa de horário e incluir mensagem de contingência caso a API externa fique indisponível.
