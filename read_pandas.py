import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots



def read_my_csv():
    df = pd.read_csv("data/ekg_data/01_Ruhe.txt", sep="\t", header=None)
    df.columns = ["Messwerte in mV", "Zeit in ms"]
    return df

def read_activity_csv():
    df = pd.read_csv("data/activities/activity.csv")
    df_power = df[["HeartRate", "PowerOriginal"]]
    #df_power = df_power.reset_index(drop=True)  
    df_power["time_in_s"] = np.arange(len(df_power))
    df_power["time_in_min"] = df_power["time_in_s"] / 60
    return df_power

def make_plot(df):
    fig = px.line(df.head(2000), x="Zeit in ms", y="Messwerte in mV")
    return fig

ZONES = {
    "Zone_1": {"label": "Zone 1 – Regeneration", "color": "#a8d5e2", "min": 0.0, "max": 0.6},
    "Zone_2": {"label": "Zone 2 – Grundlage",    "color": "#90ee90", "min": 0.6, "max": 0.7},
    "Zone_3": {"label": "Zone 3 – Aerob",         "color": "#ffd700", "min": 0.7, "max": 0.8},
    "Zone_4": {"label": "Zone 4 – Schwelle",      "color": "#ff8c00", "min": 0.8, "max": 0.9},
    "Zone_5": {"label": "Zone 5 – Maximal",       "color": "#ff3333", "min": 0.9, "max": 999},
}

def add_zones(df, HR_max):
    for zone, props in ZONES.items():
        df[zone] = (df["HeartRate"] >= props["min"] * HR_max) & (df["HeartRate"] <  props["max"] * HR_max)
    df["Zone"] = df[list(ZONES.keys())].idxmax(axis=1)
    return df

def make_power_hr_plot(df, HR_max):
    fig = make_subplots(specs=[[{"secondary_y": True}]])

    
    for zone, props in ZONES.items():
        mask = df["Zone"] == zone
        hr_masked = df["HeartRate"].where(mask)
        fig.add_trace(go.Scatter(
            x=df["time_in_min"],
            y=hr_masked,
            mode="lines",
            line=dict(color=props["color"], width=2.5),
            name=props["label"],
            legendgroup=zone,
            showlegend=True,
            hovertemplate="%{y} bpm<extra></extra>"
        ), secondary_y=False)

    
    for zone, props in ZONES.items():
        if props["min"] == 0.0:
            continue  # unterste Grenze weglassen
        fig.add_hline(
            y=props["min"] * HR_max,
            line=dict(color=props["color"], width=1, dash="dash"),
            secondary_y=False,
        )

    # Power-Linie
    fig.add_trace(go.Scatter(
        x=df["time_in_min"],
        y=df["PowerOriginal"],
        mode="lines",
        line=dict(color="rgba(0,100,255,0.6)", width=1.7),
        name="Power (W)",
        hovertemplate="%{y} W<extra></extra>",
        hoveron="points",
    ), secondary_y=True)

    fig.update_layout(
        xaxis_title="Zeit in min",
        hovermode="x",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
    )
    fig.update_yaxes(title_text="Herzfrequenz (bpm)", secondary_y=False, range=[40, 220])
    fig.update_yaxes(title_text="Power (W)", secondary_y=True)

    return fig

def sekunden_zu_minuten_sekunden(sekunden):
    minuten = sekunden // 60
    rest_sekunden = sekunden % 60
    return f"{minuten} min {rest_sekunden} s"

def time_in_zones(df):
    result = []
    for zone, props in ZONES.items():
        mask = df["Zone"] == zone
        zeit_s = mask.sum()
        avg_power = df.loc[mask, "PowerOriginal"].mean()
        result.append({
            "Zone": props["label"],
            "Zeit": sekunden_zu_minuten_sekunden(zeit_s),
            "Ø Leistung (W)": round(avg_power, 3) 
        })
    return pd.DataFrame(result)

if __name__ == "__main__":
    df_activity = read_activity_csv()
    print(df_activity.head())