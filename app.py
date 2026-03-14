
import streamlit as st 
import pickle
import numpy as np
data=open('logistic_model.pkl','rb')

model=pickle.load(data)


flower=['Setosa','versicolor','virginica']

st.title('🌼Iris flower Prediction App')

sepal_length=st.number_input("Sepal Length")
sepal_width=st.number_input("Sepal Width")
petal_length=st.number_input("Petal Length")
petal_width=st.number_input("Petal Width")


if st.button("Predict"):
    features=np.array([[sepal_length,sepal_width,petal_length,petal_width]])
    prediction=model.predict(features)[0]
    # print(prediction)

    flower_name=flower[prediction]
    st.success(f"Predicted flower:{flower_name}")