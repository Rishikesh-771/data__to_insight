# Data to Insight Conversion

## Question
Which mutation type is most frequent and what is the pathogenic frequency?

## Steps to make project 
### Step 1
create a home directory named data_to_insight

### Step 2
create 3 folders named data,scripts,results

### Step 3
load cancer data into the file data.csv within data

### Step 4
write a script to calculate
1. Most frequent category (mode with count)
2. Average of the numerical variable
   
```import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv('../data/data.csv')

# Most frequent TYPE
most_freq_type = data['type'].mode()[0]
type_count = data['type'].value_counts()[most_freq_type]

# Convert clinical to numeric
data['clinical_numeric'] = data['clinical'].map({
    'benign': 0,
    'pathogenic': 1
})

# Average (pathogenic frequency)
avg = data['clinical_numeric'].mean()

# Save results
with open('../results/output.txt', 'w') as f:         
    f.write(f"Most frequent mutation type: {most_freq_type} (Count: {type_count})\n")
    f.write(f"Pathogenic frequency (average): {avg}\n")

# Plot (clinical distribution)
data['clinical'].value_counts().plot(kind='bar')
```
### Step 5
run this script using the command "`python3 analysis.py`"

### Step 6
result is generated as chart.png and output.txt

### Step 7 
push the entire project onto github using the command "_`git push`_"

## Input
data/data.csv

## Output
results/output.txt 
results/chart.png 

## Final Answer
- Most frequent mutation type: single nucleotide variant  
- Pathogenic frequency: 0.304 (30%)
