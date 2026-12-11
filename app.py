import streamlit as st
import urllib.parse
import datetime

st.set_page_config(page_title="Assistance + Boutique Congo", page_icon="🩺")

# TON NUMERO - DÉJÀ MIS : 06-803-89-75
TON_NUMERO = "242068038975"

# --- PRIX DES PANNES - TOI TU CHANGES ICI ---
PRIX = {
    "L'ordinateur ne démarre pas": "50.000 FCFA",
    "Ordinateur lent": "10.000 FCFA",
    "Écran noir": "25.000 FCFA",
    "Écran bleu": "15.000 FCFA",
    "S'allume et s'éteint": "15.000FCFA",
    "Virus informatique": "5000 FCFA",
    "Imprimante ne s'allume pas": "50 000 FCFA",
    "Bourrage papier": "5.000 FCFA",
    "Pas de connexion Internet": "5000 FCFA",
    "Installation logiciel": "5.000 FCFA",
    "Installation Pack Office": "2.500 FCFA",
}

# --- MENU A GAUCHE : LES DEUX TRAITS ☰ ---
st.sidebar.title("☰ Menu")
choix_menu = st.sidebar.radio(
    "Aller à :",
    ["🏠 Accueil", "🛍️ Boutique", "🩺 Assistance / Dépannage", "🖥️ Assistance à Distance"]
)
st.sidebar.write("---")
st.sidebar.write("📍 Pointe-Noire | Brazzaville")
st.sidebar.write("📞 WhatsApp : 24206-803-89-75")
# ================= ACCUEIL =================
if choix_menu == "🏠 Accueil":
    # TA PHOTO MJ TECH SERVICES
    st.image("ChatGPT Image 26 sept. 2026, 12_06_46.png", use_container_width=True)

    st.title("🩺 MJ TECH SERVICES")
    st.write("**Votre sécurité numérique, notre priorité !**")
    st.write("📍 Intervention partout à Pointe-Noire")
    st.write("📞 **WhatsApp : 06-803-89-75**")
    
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🩺 Dépannage")
        st.write("Ordinateur, Imprimante, Réseau")
        st.write("Je viens chez toi ou à distance.")
    with col2:
        st.subheader("🛍️ Boutique")
        st.write("Chargeur PC, Clé USB, Disque Dur, Clavier")
        st.write("Commande sur WhatsApp.")
    
    st.write("---")
    st.subheader("⭐ Nos services populaires")
    st.write("✅ Maintenance informatique - Diagnostic et réparation")
    st.write("✅ Installation & maintenance réseaux")
    st.write("✅ Installation et configuration de caméras")
    st.write("✅ Installation Pack Office")
    st.write("✅ Assistance à Distance AnyDesk")
    st.write("✅ Vente Chargeur, Clé USB, Disque Dur, Clavier")


# ================= BOUTIQUE =================
elif choix_menu == "🛍️ Boutique":
    st.title("🛍️ Boutique - Ce que je vends")
    st.write("Choisis un article et commande sur WhatsApp : 06-803-89-75")
    
    # --- TA BOUTIQUE - CHANGE LES PRIX ICI ---
    boutique = [
        {"emoji": "🔌", "nom": "Chargeur PC", "prix": "12.000 FCFA", "desc": "Pour HP, Lenovo, Dell, Toshiba. Dis-moi ta marque de PC."},
        {"emoji": "💾", "nom": "Clé USB", "prix": "7.000 FCFA", "desc": "32 Go - Pour tes fichiers, photos, cours. Neuve."},
        {"emoji": "💽", "nom": "Disque Dur", "prix": "15.000 FCFA", "desc": "500 Go - Pour augmenter la mémoire de ton PC."},
        {"emoji": "⌨️", "nom": "Clavier", "prix": "10.000 FCFA", "desc": "Clavier neuf, avec ou sans fil. Pour PC fixe ou portable."},
    ]

    nom_client = st.text_input("Ton nom pour commander", placeholder="Ex: Fortune")
    tel_client = st.text_input("Ton téléphone", placeholder="Ex: 06 XX XX XX")

    for article in boutique:
        col1, col2 = st.columns([1, 3])
        with col1:
            st.markdown(f"<div style='font-size:60px; text-align:center;'>{article['emoji']}</div>", unsafe_allow_html=True)
        with col2:
            st.subheader(article['nom'])
            st.write(article['desc'])
            st.success(f"💰 Prix : {article['prix']}")
            if st.button(f"Commander {article['nom']}", key=article['nom']):
                if nom_client and tel_client:
                    msg = f"Bonjour, je veux commander : {article['nom']} - Prix : {article['prix']}. Mon nom : {nom_client}, Mon téléphone : {tel_client}"
                    lien = f"https://wa.me/{TON_NUMERO}?text={urllib.parse.quote(msg)}"
                    st.link_button("🟢 Commander sur WhatsApp", lien)
                else:
                    st.warning("⚠️ Mets ton nom et ton téléphone en haut d'abord.")
        st.write("---")

# ================= ASSISTANCE =================
elif choix_menu == "🩺 Assistance / Dépannage":
    st.title("🩺 Déclaration d'une panne")
    st.subheader("Quel équipement a un problème ?")
    col1, col2 = st.columns(2)
    with col1:
        btn_ordi = st.button("💻 Ordinateur", use_container_width=True)
        btn_reseau = st.button("📶 Réseau / Internet", use_container_width=True)
    with col2:
        btn_imprim = st.button("🖨️ Imprimante", use_container_width=True)
        btn_autre = st.button("⚙️ Autres", use_container_width=True)
    
    if "categorie" not in st.session_state: st.session_state.categorie = None
    if btn_ordi: st.session_state.categorie = "Ordinateur"
    if btn_imprim: st.session_state.categorie = "Imprimante"
    if btn_reseau: st.session_state.categorie = "Réseau / Internet"
    if btn_autre: st.session_state.categorie = "Autres"

    problemes = {
        "Ordinateur": ["L'ordinateur ne démarre pas","Ordinateur lent","Écran noir","Virus informatique","S'allume et s'éteint",],
        "Imprimante": ["Imprimante ne s'allume pas","Bourrage papier","Impression floue"],
        "Réseau / Internet": ["Pas de connexion Internet","Wi-Fi non détecté"],
        "Autres": ["Installation logiciel","Installation Pack Office","Mot de passe oublié"]
    }
    if st.session_state.categorie:
        probleme = st.selectbox("Choisis ton problème :", problemes[st.session_state.categorie])
        st.info(f"💰 Prix : {PRIX.get(probleme, 'À remplir')}")
        nom = st.text_input("Nom complet")
        telephone = st.text_input("Téléphone")
        description = st.text_area("Décrivez le problème")
        lieu = st.selectbox("Lieu", ["Pointe-Noire","Brazzaville","Dolisie","Autre"])
        st.subheader("📅 Quand je passe ?")
        mode = st.radio("Mode", ["🏠 Sur place - Je viens chez toi", "🖥️ À distance - Par AnyDesk"])
        jour = st.date_input("Choisis le jour", datetime.date.today())
        heure = st.selectbox("Choisis l'heure", ["08:00 - 09:00","09:00 - 10:00","10:00 - 11:00","14:00 - 15:00","15:00 - 16:00","16:00 - 17:00"])
        if st.button("✅ Envoyer sur WhatsApp"):
            if nom and telephone:
                msg = f"Bonjour, j'ai besoin d'aide.\n- Client: {nom}\n- Tel: {telephone}\n- Panne: {probleme}\n- Prix: {PRIX.get(probleme)}\n- Lieu: {lieu}\n- Mode: {mode}\n- Jour: {jour}\n- Heure: {heure}\n- Description: {description}"
                st.link_button("🟢 Envoyer sur WhatsApp", f"https://wa.me/{TON_NUMERO}?text={urllib.parse.quote(msg)}")
            else:
                st.warning("Mets ton nom et ton téléphone")

# ================= A DISTANCE =================
elif choix_menu == "🖥️ Assistance à Distance":
    st.title("🖥️ Assistance à Distance - AnyDesk")
    st.write("Pour : Installation Pack Office, Logiciels, Problème simple sans déplacer.")
    st.warning("**3 étapes :**")
    st.write("1. Télécharge AnyDesk")
    st.link_button("⬇️ Télécharger AnyDesk", "https://anydesk.com/fr/downloads")
    st.write("2. Ouvre-le, tu verras ton Code à 9 chiffres")
    st.write("3. Appelle-moi au 06-803-89-75 et donne-moi ton code, je travaille.")
    code = st.text_input("Ton Code AnyDesk", placeholder="Ex: 123 456 789")
    nom2 = st.text_input("Ton nom")
    if st.button("✅ Envoyer mon Code AnyDesk"):
        msg = f"Bonjour, Assistance à distance. Mon nom: {nom2}, Mon Code AnyDesk: {code}, Je veux: Installation Pack Office"
        st.link_button("🟢 Envoyer sur WhatsApp", f"https://wa.me/{TON_NUMERO}?text={urllib.parse.quote(msg)}")
