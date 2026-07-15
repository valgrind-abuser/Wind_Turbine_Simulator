# read file with Turbine Specs (TrubineSpecs.csv) and Weather Data (WeatherData.csv) and create a new csv file with the combined data
import csv
import sys
import argparse
from WindTurbine import WindTurbine
from simulation import generate_graph

if len(sys.argv) < 3:
    print("Please provide the paths to both the TurbineSpecs.csv and WeatherData.csv files as command line arguments.")
    sys.exit(1)

parser = argparse.ArgumentParser(description='Combine Turbine Specs and Weather Data into a new CSV file.')
parser.add_argument('turbine_specs', type=str, help='Path to the TurbineSpecs.csv file')
parser.add_argument('weather_data', type=str, help='Path to the WeatherData.csv file')
parser.add_argument('output_file', type=str, help='Path to the output CSV file')
args = parser.parse_args()

with open(args.turbine_specs, 'r') as turbine_file, open(args.weather_data, 'r') as weather_file, open(args.output_file, 'w', newline='') as output_file:
    turbine_reader = csv.DictReader(turbine_file)
    weather_reader = csv.DictReader(weather_file)
    fieldnames = turbine_reader.fieldnames + weather_reader.fieldnames
    writer = csv.DictWriter(output_file, fieldnames=fieldnames)
    
    writer.writeheader()
    
    for turbine_row in turbine_reader:
        for weather_row in weather_reader:
            combined_row = {**turbine_row, **weather_row}
            writer.writerow(combined_row)
        weather_file.seek(0)  # Reset the weather file reader to the beginning for the next turbine row
        next(weather_reader)  # Skip the header row of the weather files
    
# get data from the combined csv file and calculate the power output for each row and write it to a new csv file
with open(args.output_file, 'r') as combined_file, open('PowerOutput.csv', 'w', newline='') as power_output_file:
    combined_reader = csv.DictReader(combined_file)
    fieldnames = combined_reader.fieldnames + ['PowerOutput']
    writer = csv.DictWriter(power_output_file, fieldnames=fieldnames)
    
    writer.writeheader()
    
    for row in combined_reader:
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

print("Power output calculations completed. Results saved to PowerOutput.csv.")

print("Generating graph of Wind Turbine Performance...")
generate_graph()
