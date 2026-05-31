# app/streamlit_app.py

import streamlit as st
import pandas as pd
import joblib
import json

model = joblib.load("models/credit_risk_pipeline.joblib")

with open("models/feature_columns.json", "r") as f:
    feature_columns = json.load(f)

st.set_page_config(
    page_title="Predicción de Riesgo Crediticio",
    layout="centered"
)

st.title("Evaluación Predictiva de Riesgo Crediticio")

st.write("""
Ingrese los datos del solicitante para estimar la probabilidad de incumplimiento,
el score crediticio y la decisión sugerida.
""")

income = st.number_input("Ingreso total anual", min_value=0.0, value=120000.0)
credit = st.number_input("Monto del crédito solicitado", min_value=0.0, value=300000.0)
annuity = st.number_input("Cuota anual estimada", min_value=0.0, value=25000.0)

age = st.slider("Edad del solicitante", min_value=18, max_value=80, value=35)
years_employed = st.slider("Años de empleo", min_value=0, max_value=50, value=5)

children = st.number_input("Número de hijos", min_value=0, max_value=10, value=0)
family_members = st.number_input("Número de miembros familiares", min_value=1, max_value=15, value=2)

contract_type = st.selectbox(
    "Tipo de contrato",
    ["Cash loans", "Revolving loans"]
)

gender = st.selectbox(
    "Género",
    ["M", "F"]
)

income_type = st.selectbox(
    "Tipo de ingreso",
    ["Working", "Commercial associate", "Pensioner", "State servant", "Unemployed"]
)

education_type = st.selectbox(
    "Nivel educativo",
    [
        "Secondary / secondary special",
        "Higher education",
        "Incomplete higher",
        "Lower secondary",
        "Academic degree"
    ]
)

family_status = st.selectbox(
    "Estado familiar",
    [
        "Single / not married",
        "Married",
        "Civil marriage",
        "Separated",
        "Widow"
    ]
)

housing_type = st.selectbox(
    "Tipo de vivienda",
    [
        "House / apartment",
        "With parents",
        "Municipal apartment",
        "Rented apartment",
        "Office apartment",
        "Co-op apartment"
    ]
)

credit_income_ratio = credit / income if income > 0 else 0
annuity_income_ratio = annuity / income if income > 0 else 0

input_data = pd.DataFrame([{
    "AMT_INCOME_TOTAL": income,
    "AMT_CREDIT": credit,
    "AMT_ANNUITY": annuity,
    "AGE": age,
    "YEARS_EMPLOYED": years_employed,
    "CNT_CHILDREN": children,
    "CNT_FAM_MEMBERS": family_members,
    "CREDIT_INCOME_RATIO": credit_income_ratio,
    "ANNUITY_INCOME_RATIO": annuity_income_ratio,
    "NAME_CONTRACT_TYPE": contract_type,
    "CODE_GENDER": gender,
    "NAME_INCOME_TYPE": income_type,
    "NAME_EDUCATION_TYPE": education_type,
    "NAME_FAMILY_STATUS": family_status,
    "NAME_HOUSING_TYPE": housing_type
}])

def clasificar_riesgo(prob):
    if prob < 0.25:
        return "Riesgo bajo"
    elif prob < 0.50:
        return "Riesgo medio"
    else:
        return "Riesgo alto"

def decision_crediticia(riesgo):
    if riesgo == "Riesgo bajo":
        return "Aprobar automáticamente"
    elif riesgo == "Riesgo medio":
        return "Enviar a revisión asistida"
    else:
        return "Rechazar o solicitar garantías"

if st.button("Predecir riesgo crediticio"):
    prob_default = model.predict_proba(input_data)[0][1]
    score = round((1 - prob_default) * 1000, 0)
    riesgo = clasificar_riesgo(prob_default)
    decision = decision_crediticia(riesgo)

    st.subheader("Resultado de la evaluación")

    st.metric("Probabilidad de default", f"{prob_default:.2%}")
    st.metric("Score crediticio", int(score))
    st.metric("Nivel de riesgo", riesgo)

    st.info(f"Decisión sugerida: {decision}")

    st.write("Datos evaluados:")
    st.dataframe(input_data)