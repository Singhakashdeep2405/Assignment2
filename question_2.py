import pandas as pd
import os
import numpy as np

def analyze_temperatures():
    temps_folder = "temperatures"
    all_data = []
    
    # Read all CSV files
    for file in os.listdir(temps_folder):
        if file.endswith('.csv'):
            df = pd.read_csv(os.path.join(temps_folder, file))
            all_data.append(df)
    
    combined_df = pd.concat(all_data, ignore_index=True)
    
    # Melt the dataframe to have month-temperature pairs
    months = ['January', 'February', 'March', 'April', 'May', 'June', 
              'July', 'August', 'September', 'October', 'November', 'December']
    
    melted_df = pd.melt(combined_df, id_vars=['STATION_NAME'], value_vars=months, 
                        var_name='Month', value_name='Temperature')
    melted_df = melted_df.dropna(subset=['Temperature'])
    
    # Seasonal averages
    seasons = {
        'Summer': ['December', 'January', 'February'],
        'Autumn': ['March', 'April', 'May'],
        'Winter': ['June', 'July', 'August'],
        'Spring': ['September', 'October', 'November']
    }
    
    with open("average_temp.txt", 'w') as f:
        for season, season_months in seasons.items():
            avg_temp = melted_df[melted_df['Month'].isin(season_months)]['Temperature'].mean()
            f.write(f"{season}: {avg_temp:.1f}C\n")
    
    # Temperature range by station
    station_stats = melted_df.groupby('STATION_NAME')['Temperature'].agg(['min', 'max']).reset_index()
    station_stats['Range'] = station_stats['max'] - station_stats['min']
    max_range = station_stats['Range'].max()
    max_stations = station_stats[station_stats['Range'] == max_range]
    
    with open("largest_temp_range_station.txt", 'w') as f:
        for _, row in max_stations.iterrows():
            f.write(f"Station {row['STATION_NAME']}: Range {row['Range']:.1f}C (Max: {row['max']:.1f}C, Min: {row['min']:.1f}C)\n")
    
    # Temperature stability
    station_std = melted_df.groupby('STATION_NAME')['Temperature'].std().reset_index()
    min_std = station_std['Temperature'].min()
    max_std = station_std['Temperature'].max()
    
    stable_stations = station_std[station_std['Temperature'] == min_std]
    variable_stations = station_std[station_std['Temperature'] == max_std]
    
    with open("temperature_stability_stations.txt", 'w') as f:
        for _, row in stable_stations.iterrows():
            f.write(f"Most Stable: Station {row['STATION_NAME']}: StdDev {row['Temperature']:.1f}C\n")
        for _, row in variable_stations.iterrows():
            f.write(f"Most Variable: Station {row['STATION_NAME']}: StdDev {row['Temperature']:.1f}C\n")

if __name__ == "__main__":
    analyze_temperatures()