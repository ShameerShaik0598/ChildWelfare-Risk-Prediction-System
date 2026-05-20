import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Group and sum occurrences by abuse type
combined_df = pd.read_csv('../data/combined_abuse_data.csv')

abuse_heatmap = combined_df.pivot_table(values='occurences', index='county_name', columns='year', aggfunc='sum', fill_value=0)

plt.figure(figsize=(12, 10))
sns.heatmap(abuse_heatmap, cmap='YlOrRd')
plt.title('Abuse Cases by County and Year')
plt.xlabel('Year')
plt.ylabel('County')
plt.tight_layout()
plt.savefig('../charts/Abuse_Heatmap.png')
plt.show()
