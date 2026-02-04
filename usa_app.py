import streamlit as st
import numpy as np

import pickle 
import joblib 

model = joblib.load('Martins_lin_model.pkl')

st.header('USA Housing Price Prediction')

st.write('This Model Predicts the house price of USA')
st.sidebar.subheader('Input')
st.sidebar.write('Provide Inputs')

income = st.sidebar.number_input('Avg. Area Income')
age = st.sidebar.number_input('Avg. Area House Age')
room = st.sidebar.slider('Avg. Area Number of Rooms',0,10,2)
bedroom = st.sidebar.number_input('Avg. Area Number of Bedrooms')
population = st.sidebar.number_input('Area Population')


input = np.array([income,age,room,bedroom,population]).reshape(1,-1)

if st.button('Predict'):
    result = model.predict(input)
    st.write(f'The price is {result}')