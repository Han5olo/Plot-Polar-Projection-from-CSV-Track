# Plot-Polar-Projection-from-CSV-Track

Plots a polar projection, input is a csv file

Default location for input files:

```
/input
```

Default output:

```
/output
```

# Create Environment  

```bash
conda env create -f environment.yml
```

```bash
conda activate plot-ship-track
```

# Adjust the script

- Adjust keys from csv in the python script: ```make_track.py```
- Instert csv files in input folder, you can change the input file in the run.sh
- Remove the sample file in the input folder
- The files will be saved as pnd, you can change is in the run.sh


# How run run script


Run:
```
bash run.sh
```
This will loop thouh each file in the input directory and runs the script.