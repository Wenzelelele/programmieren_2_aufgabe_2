import streamlit as st
import read_data
person_data= read_data.load_person_data()
Personenliste = read_data.get_persons_list(person_data)


# Eine Überschrift der ersten Ebene
st.write("# EKG APP")

# Eine Überschrift der zweiten Ebene
st.write("## Versuchsperson auswählen")
if 'current_user' not in st.session_state:
    st.session_state.current_user = Personenliste[0] if Personenliste else "None"

current_user = st.selectbox(
    'Versuchsperson',
    options=Personenliste,
    key="sbVersuchsperson"
)
st.session_state.current_user = current_user  # Session State aktuell halten
# Paket zum anzeigen der Bilder
from PIL import Image
# Laden eines Bilds
# Standardbild
picture_path = "data/pictures/none.jpg"
# Anlegen des Session State. Bild, wenn es kein Bild gibt
if 'picture_path' not in st.session_state:
    st.session_state.picture_path = 'data/pictures/none.jpg'

# ...

# Suche den Pfad zum Bild, aber nur wenn der Name bekannt ist
if st.session_state.current_user in Personenliste:
    st.session_state.picture_path = read_data.find_person_data_by_name(st.session_state.current_user)["picture_path"]

# ...

# Öffne das Bild und Zeige es an
image = Image.open(st.session_state.picture_path)
st.image(image, caption=st.session_state.current_user)