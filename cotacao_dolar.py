# Projeto: Consumo de API com Streamlit
# Autor: Rafael Souza de Pinho

import requests
import streamlit as st

#Configuração da página
st.title('💰Cotação do Dólar💰')
st.write('Consulte a cotação atual e converta Reais em Dólares.') # escreve um texto

#Consulta a cotação do dolar
url = 'https://economia.awesomeapi.com.br/last/USD-BRL'

try:
    resposta = requests.get(url, timeout=10)
    resposta.raise_for_status()  # gera erro se a API retornar 404, 500, etc.
    dados = resposta.json()
    valor_dolar = float(dados['USDBRL']['bid'])
except requests.exceptions.ConnectionError:
    st.error('Sem conexão com a internet. Verifique sua rede e tente novamente.')
    st.stop()
except requests.exceptions.Timeout:
    st.error('A API demorou demais para responder. Tente novamente em instantes.')
    st.stop()
except requests.exceptions.HTTPError:
    st.error('A API de cotação está com problemas no momento.')
    st.stop()
except (KeyError, ValueError):
    st.error('Recebi uma resposta inesperada da API.')
    st.stop()

#Exibir cotação
st.metric('Cotação atual do dolar', f'R$ {valor_dolar:.2f}') # Metric exibe os dados

#Entrada do valor em reais
reais = st.number_input('Digite o valor em Reais(R$): ', min_value=0.0, step=1.0)

#Realizar conversão
if st.button('Converter'):
    dolares = reais/valor_dolar
    st.success(f'O valor R$ {reais:.2f} equivalem a U$ {dolares:.2f}')