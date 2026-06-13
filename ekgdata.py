import json
from blinker import signal
import pandas as pd
import plotly.express as px
import person

# %% Objekt-Welt

# Klasse EKG-Data für Peakfinder, die uns ermöglicht peaks zu finden

class EKGdata:

## Konstruktor der Klasse soll die Daten einlesen

    def __init__(self, ekg_dict):
        #pass
        self.id = ekg_dict["id"]
        self.date = ekg_dict["date"]
        self.data = ekg_dict["result_link"]
        self.df = pd.read_csv(self.data, sep='\t', header=None, names=['Messwerte in mV','Zeit in ms',])
        self.df = self.df.iloc[:5000]  # Entferne die erste Zeile, da sie nur die Spaltennamen enthält


    def plot_time_series(self):

        # Erstellte einen Line Plot, der ersten 2000 Werte mit der Zeit aus der x-Achse
        self.fig = px.line(self.df, x="Zeit in ms", y="Messwerte in mV")
        #return self.fig 
    
    def load_by_id(self, id):
        persons = person.get_person_data()
        for person in persons:
            for ekg in person.ekg_tests:
                if ekg["id"] == id:
                    return EKGdata(ekg)
        return None
    
    def find_peaks(self, threshold=0.9):
        signal = self.df["Messwerte in mV"]
    
        is_peak = (
            (signal > signal.shift(1)) &
            (signal >= signal.shift(-1)) &
            (signal > threshold * signal.max())
        )
        return self.df["Zeit in ms"][is_peak]

    def estimate_hr(self, threshold=0.9):
        peak_times = self.find_peaks(threshold)
        num_peaks = len(peak_times)
        duration_min = (self.df["Zeit in ms"].max() - self.df["Zeit in ms"].min()) / 60000
        return num_peaks / duration_min
    
    def plot_time_series_with_peaks(self, window_size=200, threshold_factor=1.2):
        self.plot_time_series()
    
        signal = self.df["Messwerte in mV"]
        rolling_mean = signal.rolling(window=window_size).mean()
    
        is_peak = (
        (signal > signal.shift(1)) &
        (signal >= signal.shift(-1)) &
        (signal > rolling_mean * threshold_factor)
        )
    
        peak_times = self.df["Zeit in ms"][is_peak]
        peak_values = signal[is_peak]
    
        self.fig.add_scatter(
            x=peak_times,
            y=peak_values,
            mode='markers',
            marker=dict(color='red', size=8),
            name='Peaks'
        )
        return self.fig
    
    def max_hr(self,):
        peak_times = self.find_peaks()
        rr_intervals_ms = peak_times.diff()
        hr_per_beat = 60000 / rr_intervals_ms
        return hr_per_beat.max()
    


if __name__ == "__main__":
    print("This is a module with some functions to read the EKG data")
    file = open("data/person_db.json")
    person_data = json.load(file)
    ekg_dict = person_data[0]["ekg_tests"][0]
    print(ekg_dict)
    ekg = EKGdata(ekg_dict)
    print(ekg.df.head())
    show_plot = ekg.plot_time_series_with_peaks()
    show_plot.show()
