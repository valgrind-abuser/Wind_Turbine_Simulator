COMBINED ?= Combined.csv
POWER_OUTPUT ?= PowerOutput.csv

.PHONY: clean
clean:
	rm -f $(COMBINED) $(POWER_OUTPUT)
	