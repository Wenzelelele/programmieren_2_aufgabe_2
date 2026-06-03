import pandas as pd
import numpy as np
import plotly.express as px



def read_data(data_path):
    df = pd.read_csv(data_path)

    df_power = df[["PowerOriginal"]].copy()
    df_power["time_in_s"] = np.arange(len(df_power))
    df_power["time_in_min"] = df_power["time_in_s"] / 60

    return df_power

print(read_data(data_path="data/activities/activity.csv"))

def find_best_power(df, window_size, time_factor = 1):
    adj_window_size = int(window_size * time_factor)
    rolling_power = df["PowerOriginal"].rolling(window=adj_window_size).mean()
    best_power = rolling_power.max()
    return best_power
#print(find_best_power(read_data(data_path="data/activities/activity.csv"), window_size=20))
def window_list(df): 
    max_window = len(df)
    return np.arange(1, max_window + 1)


def find_all_windows(window_list, df):
    power_list = []

    for window in window_list:
        power_list.append({
            "Window": window,
            "Best_Power": find_best_power(df, window)
        })

    return pd.DataFrame(power_list)
#print(find_all_windows(window_list, read_data(data_path="data/activities/activity.csv")))


def make_power_plot(df):
    fig = px.line(df, x="Window", y="Best_Power", title="Maximale Leistung über verschiedene Zeitfenster")
    fig.update_layout(xaxis_title="Zeitfenster (Sekunden)", yaxis_title="Maximale Leistung (Watt)")
    return fig



show_plot = make_power_plot(find_all_windows(window_list(read_data("data/activities/activity.csv")), read_data("data/activities/activity.csv")))
show_plot.show()
save_path = "data/activities/power_curve.png"
show_plot.write_image(save_path)
