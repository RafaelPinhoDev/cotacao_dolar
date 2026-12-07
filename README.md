# 💰COTAÇÃO DÓLAR 💰

Aplicação web simples que consome uma API pública para exibir a cotação atual do dólar (USD → BRL) e converter valores de Reais para Dólares em tempo real.

## 📌 Sobre o projeto

Este projeto foi desenvolvido para praticar o **consumo de APIs REST** com Python e a criação de interfaces web interativas usando o **Streamlit**. A cotação é obtida da [AwesomeAPI](https://docs.awesomeapi.com.br/api-de-moedas), que fornece dados de câmbio atualizados.

## ✨ Funcionalidades

- Consulta da cotação atual do dólar em relação ao real
- Exibição do valor em destaque com `st.metric`
- Campo para digitar o valor em Reais (R$)
- Conversão instantânea para Dólares (US$) ao clicar em **Converter**

## 🛠️ Tecnologias utilizadas

- [Python 3](https://www.python.org/)
- [Streamlit](https://streamlit.io/)
- [Requests](https://requests.readthedocs.io/)
- [AwesomeAPI](https://docs.awesomeapi.com.br/api-de-moedas) (API de cotações)

## 🚀 Como executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/seu-repositorio.git
   cd seu-repositorio
   ```

2. Instale as dependências:
   ```bash
   pip install streamlit requests
   ```

3. Execute a aplicação:
   ```bash
   streamlit run cotacao_dolar.py
   ```

4. Acesse no navegador (normalmente em `http://localhost:8501`).

## 💡 Como funciona

1. O app faz uma requisição `GET` para `https://economia.awesomeapi.com.br/last/USD-BRL`
2. Extrai o valor de compra (`bid`) do JSON retornado
3. Exibe a cotação na tela
4. Divide o valor em Reais informado pela cotação para obter o equivalente em Dólares

## 👨‍💻 Autor

**Rafael Souza de Pinho**


**Meu Linktree**
[![Linktree](https://img.shields.io/badge/Linktree-39E09B?style=for-the-badge&logo=linktree&logoColor=white)](https://linktr.ee/rafaelsouzapinho)

