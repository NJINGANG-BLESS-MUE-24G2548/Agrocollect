import streamlit as st
import json, os, uuid
from datetime import datetime

DATA_FILE = "data/reponses.json"
os.makedirs("data", exist_ok=True)

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except:
            return []

def save_data(records):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

st.set_page_config(page_title="AgroCollect", page_icon="🌿")
st.sidebar.title("🌿 AgroCollect")
page = st.sidebar.selectbox("Navigation", ["🏠 Accueil", "📋 Enquête", "📊 Dashboard"])

if page == "🏠 Accueil":
    st.title("🌿 AgroCollect")
    st.subheader("Collecte de données Agricoles & Élevage")
    records = load_data()
    st.metric("Total répondants", len(records))
    st.success("Participez à l'enquête nationale!")

elif page == "📋 Enquête":
    st.title("📋 Enquête AgroCollect")
    with st.form("enquete"):
        col1, col2 = st.columns(2)
        with col1:
            nom = st.text_input("Nom *")
            email = st.text_input("Email *")
            region = st.selectbox("Région *", [
                "Boucle du Mouhoun", "Cascades", "Centre",
                "Centre-Est", "Centre-Nord", "Centre-Ouest",
                "Est", "Hauts-Bassins", "Nord", "Sahel", "Sud-Ouest"
            ])
        with col2:
            prenom = st.text_input("Prénom *")
            telephone = st.text_input("Téléphone")
            sexe = st.selectbox("Genre", ["Homme", "Femme", "Non précisé"])

        type_activite = st.selectbox("Type d'activité *", [
            "Agriculture vivrière", "Maraîchage",
            "Élevage bovin", "Élevage avicole",
            "Polyculture-élevage", "Agriculture commerciale"
        ])

        col3, col4 = st.columns(2)
        with col3:
            superficie = st.number_input("Superficie (ha)", min_value=0.0, step=0.5)
        with col4:
            animaux = st.number_input("Nombre d'animaux", min_value=0)

        cultures = st.multiselect("Cultures pratiquées", [
            "Maïs", "Sorgho", "Mil", "Riz",
            "Arachide", "Coton", "Légumes", "Fruits"
        ])

        problemes = st.multiselect("Problèmes rencontrés", [
            "Sécheresse", "Ravageurs", "Accès au marché",
            "Financement", "Intrants coûteux", "Changement climatique"
        ])

        commentaire = st.text_area("Commentaires")
        consent = st.checkbox("J'accepte que mes données soient utilisées à des fins de recherche.")
        submitted = st.form_submit_button("🌿 Soumettre l'enquête")

        if submitted:
            if not nom or not prenom or not email:
                st.error("⚠️ Veuillez remplir tous les champs obligatoires!")
            elif not consent:
                st.error("⚠️ Veuillez accepter les conditions!")
            else:
                record = {
                    "id": str(uuid.uuid4())[:8].upper(),
                    "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                    "nom": nom,
                    "prenom": prenom,
                    "email": email,
                    "telephone": telephone,
                    "region": region,
                    "sexe": sexe,
                    "activite": type_activite,
                    "superficie": superficie,
                    "animaux": animaux,
                    "cultures": ", ".join(cultures),
                    "problemes": ", ".join(problemes),
                    "commentaire": commentaire
                }
                records = load_data()
                records.append(record)
                save_data(records)
                st.success("✅ Enquête soumise! Référence: " + record["id"])
                st.balloons()

elif page == "📊 Dashboard":
    st.title("📊 Tableau de bord")
    records = load_data()
    st.metric("Total répondants", len(records))

    if records:
        import pandas as pd
        df = pd.DataFrame(records)
        st.subheader("📍 Répartition par région")
        st.bar_chart(df["region"].value_counts())
        st.subheader("🌾 Types d'activités")
        st.bar_chart(df["activite"].value_counts())
        st.subheader("📋 Toutes les réponses")
        st.dataframe(df[["id","date","nom","prenom","region","activite"]])
    else:
        st.info("🌱 Aucune donnée pour l'instant. Remplissez l'enquête!")
