import streamlit as st
import person
import ekgdata
from PIL import Image

persons = person.get_person_data()
Personenliste = [person.get_full_name() for person in persons]


# Eine Überschrift der ersten Ebene
st.write("# EKG APP")
#st.write(Personenliste)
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
current_person = person.get_person_object_by_full_name(st.session_state.current_user)
if current_person:
    column1, column2 = st.columns(2)
    with column2:
        image = Image.open(current_person.picture_path)
        st.image(image, caption=current_person.get_full_name())
    with column1:
        st.write(f"**Alter:** {current_person.age}")
        st.write(f"**Geschlecht:** {current_person.gender}")
        st.write(f"**Geburtsjahr:** {current_person.date_of_birth}")
        st.write(f"**Maximale Herzfrequenz:** {current_person.max_hr:.0f} BPM")  
    
    
else:
    image = Image.open("data/pictures/none.jpg")
    st.image(image, caption="Keine Person ausgewählt")

if current_person and current_person.ekg_tests:
    ekg_dict = current_person.ekg_tests[0]
    ekg = ekgdata.EKGdata(ekg_dict)
    
    fig = ekg.plot_time_series_with_peaks()
    st.plotly_chart(fig)
    st.write(f"**EKG Testdatum:** {ekg_dict['date']}")
    mean_hr = ekg.estimate_hr()
    column1, column2 = st.columns(2)
    column1.metric("Ø Herzfrequenz EKG:", f"{mean_hr:.1f} BPM") 
    column2.metric("Max. Herzfrequenz EKG:", f"{ekg.max_hr():.0f} BPM")

else:
    st.write("Keine EKG-Daten für diese Person vorhanden.")

