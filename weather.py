# use weather data from WeatherData.csv to calculate the power output of a wind turbine using the WindTurbine class and write the results to a new csv file

import csv
from WindTurbine import WindTurbine

with open('WeatherData.csv', 'r') as weather_file, open('PowerOutput.csv', 'w', newline='') as output_file:
    weather_reader = csv.DictReader(weather_file)
    fieldnames = weather_reader.fieldnames + ['PowerOutput']
    writer = csv.DictWriter(output_file, fieldnames=fieldnames)
    
    writer.writeheader()
    
    for row in weather_reader:
        radius = float(row['radius'])
        efficiency = float(row['efficiency'])
        cut_in_speed = float(row['cut_in_speed'])
        rated_speed = float(row['rated_speed'])
        cut_out_speed = float(row['cut_out_speed'])
        max_power = float(row['max_power'])
        wind_speed = float(row['wind_speed'])
        air_density = float(row['air_density'])
        
        turbine = WindTurbine(radius, efficiency, cut_in_speed, rated_speed, cut_out_speed, max_power)
        power_output = turbine.calculate_power(wind_speed, air_density)
        
        row['PowerOutput'] = power_output
        writer.writerow(row)