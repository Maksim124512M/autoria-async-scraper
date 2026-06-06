import streamlit as st
import pandas as pd

st.set_page_config(page_title='Auto.ria Analytics', layout='wide')
st.title('🚗 Моніторинг ринку Auto.ria')

@st.cache_data
def load_data():
    df = pd.read_csv('cars.csv', sep=';')

    df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

    if 'price' in df.columns:
        df['price'] = df['price'].astype(str)
    
        df['price'] = df['price'].str.replace(r'[^\d]', '', regex=True)
        df['price'] = df['price'].replace('', None)
        df['price'] = pd.to_numeric(df['price'], errors='coerce')
    
        df = df.dropna(subset=['price'])
        df['price'] = df['price'].astype(int)

    return df

df = load_data()


model_list = df['name'].unique()
selected_model = st.sidebar.selectbox('Обери авто:', model_list)

filtered_df = df[df['name'] == selected_model]

avg_price = filtered_df['price'].mean()
total_cars = len(filtered_df)

min_price = filtered_df['price'].min() 

col1, col2, col3 = st.columns(3)
col1.metric('Всього знайдено авто', f'{total_cars} шт.')
col2.metric('Середня ціна на ринку', f'${avg_price:,.0f}')
col3.metric('Найнижча ціна', f'${min_price:,.0f}', delta='- ШАНС!', delta_color='inverse')

st.markdown('---')

st.subheader(f'Всі оголошення по {selected_model}')
st.dataframe(df[['name', 'price', 'mileage', 'type', 'type_fuel']])