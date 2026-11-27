import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='DashVacina', layout='wide')

df = pd.read_csv('vacinacao.csv')

st.title('Informações gráficas sobre casos de Vacinação')

df['date'] = pd.to_datetime(df['date'])

colunas_numericas = ['total_vaccinations', 'people_fully_vaccinated', 'daily_vaccinations']

for i in colunas_numericas:
  df[i] = pd.to_numeric(df[i], errors='coerce')

df['location'] = df['location'].str.strip()

df['location'] = df['location'].str.upper()

df['location'] = df['location'].str.replace('BRAZIL', 'BRASIL')

fig1 = px.line(df, x = 'date', y = 'total_vaccinations',
               color = 'location', title = 'Total de pessoas vacinadas')
fig1.update_layout(xaxis_title='Data', yaxis_title='Total de Pessoas Vacinadas')
fig1.show()

df_filtro1 = df.query('location == "BRASIL" or location == "INDIA" or location == "UNITED STATES"')

fig2 = px.pie(df_filtro1, values = 'people_fully_vaccinated', names = 'location',
              title = 'Dados comparativos de pessoas totalmente vacinadas')
fig2.show()

df_filtro2 = df.query('location == "ASIA" or location == "CHINA"')

fig3 = px.histogram(df_filtro2, x = 'date', y = 'daily_vaccinations',
                    color = 'location',
                    title = 'Dados comparativos de pessoas diariamente vacinadas',
                   barmode="group", text_auto=True)
fig3.update_layout(xaxis_title = 'Data', yaxis_title = 'Total')
fig3.show()

st.plotly_chart(fig1, use_container_width=True)
st.plotly_chart(fig2, use_container_width=True)
st.plotly_chart(fig3, use_container_width=True)

