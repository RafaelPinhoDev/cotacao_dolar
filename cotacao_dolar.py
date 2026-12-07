# Projeto: Consumo de API com Streamlit
# Autor: Rafael Souza de Pinho

# Importação das bibliotecas
import requests
import streamlit as st

#Configuração da página
st.title('💰Cotação do Dólar💰')
st.write('Consulte a cotação atual e converta Reais em Dólares.')

#Chave da API (vem dos Secrets do Streamlit, não fica no código)
try:
    token = st.secrets['AWESOMEAPI_TOKEN']
    headers = {'x-api-key': token}
except Exception:
    headers = {}

#Consulta a cotação do dolar
url = 'https://economia.awesomeapi.com.br/json/last/USD-BRL'

try:
    resposta = requests.get(url, headers=headers, timeout=10)
    resposta.raise_for_status()  # gera erro se a API retornar 403, 404, 429, 500, etc.
    dados = resposta.json()
    valor_dolar = float(dados['USDBRL']['bid'])
except requests.exceptions.ConnectionError:
    st.error('Sem conexão com a internet. Verifique sua rede e tente novamente.')
    st.stop()
except requests.exceptions.Timeout:
    st.error('A API demorou demais para responder. Tente novamente em instantes.')
    st.stop()
except requests.exceptions.HTTPError as e:
    st.error(f'A API de cotação retornou erro {e.response.status_code}.')
    st.stop()
except (KeyError, ValueError):
    st.error('A API retornou um valor não esperado. Tente novamente.')
    st.stop()

#Exibir cotação
st.metric('Cotação atual do dolar', f'R$ {valor_dolar:.2f}')

#Entrada do valor em reais
reais = st.number_input('Digite o valor em Reais(R$): ', min_value=0.0, step=1.0)

#Realizar conversão
if st.button('Converter'):
    dolares = reais / valor_dolar
    st.success(f'O valor R$ {reais:.2f} equivalem a U$ {dolares:.2f}')