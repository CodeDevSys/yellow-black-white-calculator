import streamlit as st

st.set_page_config(page_title="Gelb-Schwarz-Weiß Rechner")
st.title("Gelb-Schwarz-Weiß Rechner")

expression = st.text_input("Rechnung", value="")

if st.button("=", use_container_width=True):
    try:
        result = eval(expression)
        st.success(f"Ergebnis: {result}")
    except Exception:
        st.error("Fehler")
