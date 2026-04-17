import pandas as pd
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
plt.title("Clinical Distribution")
plt.savefig('../results/chart.png')
