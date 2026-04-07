import pandas as pd

def traffic_per_window(df):
    if df is None or df.empty or 'timestamp' not in df.columns:
        return None
    try:
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        # Sortir berdasarkan waktu agar grafik tidak berantakan
        df = df.sort_values('timestamp')
        return df.set_index('timestamp').resample('1min').size()
    except Exception as e:
        return None