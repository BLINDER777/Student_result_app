import streamlit as st
import pickle

model = pickle.load(open("model.pkl", "rb"))

st.title("🎓 Student Result Prediction")

hours = st.number_input("Study Hour", 0.0, 12.0, step=0.5)

if st.button("Predict"):
    result = model.predict([[hours]])

    if result[0] == 1:
        st.success("PASS ✅")
    else:
        st.error("FAIL ❌")