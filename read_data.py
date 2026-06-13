import json
import pandas as pd
# Opening JSON file
file = open("data/person_db.json")

# Loading the JSON File in a dictionary
person_data = json.load(file)

def load_person_data():
    """A Function that knows where the person database is and returns a dictionary with the persons"""
    file = open("data/person_db.json")
    person_data = json.load(file)
    return person_data


def get_persons_list(person_data):
    Personenliste=[]
    for person_dict in person_data:
        Personenliste.append(person_dict["firstname"]+" "+ person_dict["lastname"])
    return(Personenliste)
print(get_persons_list(person_data))

def find_person_data_by_name(suchstring):
    person_data = load_person_data()
    if suchstring == "None":
        return {}

    two_names = suchstring.split(" ")  # "Vorname Nachname"
    vorname = two_names[0]
    nachname = two_names[1]

    for eintrag in person_data:
        if eintrag["lastname"] == nachname and eintrag["firstname"] == vorname:
            return eintrag
    return {}

df_activity = pd.read_csv("data/activities/activity.csv")
df_activity.head()