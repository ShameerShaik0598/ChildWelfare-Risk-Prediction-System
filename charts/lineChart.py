import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Read the merged dataset
combined_df = pd.read_csv('../data/combined_abuse_data.csv')  # You should save merged data as this earlier

# Group and aggregate
yearly_summary = combined_df.groupby('year').agg({
    'occurences': 'sum',
    'data': 'sum'
}).reset_index()

# Rename columns for clarity
yearly_summary.columns = ['year', 'total_abuse_cases', 'total_victims']

# Plotting
plt.figure(figsize=(10, 6))
sns.lineplot(data=yearly_summary, x='year', y='total_abuse_cases', label='Abuse Cases', marker='o')
sns.lineplot(data=yearly_summary, x='year', y='total_victims', label='Victims', marker='o')
plt.xlabel("Year")
plt.ylabel("Count")
plt.title("Yearly Trends: Abuse Cases vs. Victims in Iowa")
plt.legend()
plt.tight_layout()

# os.makedirs('oldcharts', exist_ok=True)

# Save chart to file
output_path = os.path.join('', 'linechart_output.png')
plt.savefig(output_path)
plt.close()

print(f"Line chart saved to {output_path}")
