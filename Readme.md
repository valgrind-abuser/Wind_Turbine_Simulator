Wind Turbine Sim is a CLI Python program that takes Weather and Turbine data and calculates estimated power output for turbines in a csv file. 

MatPlotLib is used for generated PNG file with graph of PowerOutput of Turbines. All files are saved locally to working directory. Both CSV files taken as arguments in MAIN.py must be in working directory as well.  

Made for Personal Project assignment in Boot.dev

example command to run program: 
"uv run main.py WeatherData.csv TurbineSpecs.csv combined.csv"

There is a MakeFile for this program. Use "make clean" to remove generated .csv files from previous program executions.

NOTE: to clone this repository please use 'git clone https://github.com/valgrind-abuser/Wind_Turbine_Simulator' in your terminal.