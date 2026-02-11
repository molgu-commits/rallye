import streamlit as st
import pandas as pd
from PIL import Image

st.set_page_config(page_title="Quiz Wirtschaft - Kapitel 4", layout="wide")

# Speicher für die Antworten (lokal für die Session)
if 'results' not in st.session_state:
    st.session_state.results = []

st.title("🎓 Quiz: Nachhaltige Entwicklung")
st.write("Beantworten Sie die Fragen und laden Sie bei Bedarf ein Foto Ihrer Notizen hoch.")

# --- SCHÜLER INTERFACE ---
with st.container():
    st.subheader("Deine Antworten")
    with st.form("quiz_form", clear_on_submit=True):
        name = st.text_input("Name & Vorname:")
        
        q1 = st.selectbox("1. Wann ist eine Ressource unerschöpflich?", 
                         ["Bitte wählen", "Bei massiver Nutzung", "Wenn Entnahme < Regeneration", "Nur bei Erdöl"])
        
        q2 = st.radio("2. Was ist nachhaltige Entwicklung?", 
                     ["Unbegrenztes Wachstum", "Bedürfnisse heute decken, ohne Zukunft zu gefährden", "Verbot aller Industrien"])

        # FOTO BUTTON
        uploaded_file = st.file_uploader("📸 Foto deiner Notizen hochladen (Optional)", type=["jpg", "jpeg", "png"])

        submitted = st.form_submit_button("Antworten absenden")
        
        if submitted:
            if name != "" and q1 != "Bitte wählen":
                # Daten speichern
                entry = {
                    "Schüler": name,
                    "Frage 1": q1,
                    "Frage 2": q2,
                    "Foto": uploaded_file if uploaded_file else "Kein Foto"
                }
                st.session_state.results.append(entry)
                st.success("Erfolgreich abgesendet! Vielen Dank.")
            else:
                st.error("Bitte gib deinen Namen an und beantworte die Fragen.")

# --- LEHRER BEREICH (Passwortgeschützt) ---
st.markdown("---")
with st.expander("🔐 Lehrer-Bereich (Nur für Lehrkräfte)"):
    pw = st.text_input("Passwort eingeben:", type="password")
    if pw == "lehrer123": # <--- Dein Passwort hier ändern
        st.subheader("Auswertung der Ergebnisse")
        if st.session_state.results:
            df = pd.DataFrame(st.session_state.results)
            # Tabelle ohne die rohen Fotodaten anzeigen
            st.write(df[["Schüler", "Frage 1", "Frage 2"]])
            
            # Fotos einzeln anzeigen
            st.write("### 🖼️ Hochgeladene Fotos")
            for res in st.session_state.results:
                if res["Foto"] != "Kein Foto":
                    st.write(f"**Notiz von {res['Schüler']}:**")
                    st.image(res["Foto"], width=300)
            
            # Export
            csv = df[["Schüler", "Frage 1", "Frage 2"]].to_csv(index=False).encode('utf-8')
            st.download_button("Tabelle als CSV speichern", data=csv, file_name="ergebnisse.csv")
        else:
            st.info("Noch keine Antworten eingegangen.")