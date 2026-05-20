import pandas as pd
import matplotlib.pyplot as plt

# Group and sum occurrences by abuse type
combined_df = pd.read_csv('../data/combined_abuse_data.csv')

abuse_year_type = combined_df.groupby(['year', 'abuse_type'])['occurences'].sum().unstack().fillna(0)

abuse_year_type.plot(kind='bar', stacked=True, figsize=(12, 6), colormap='tab20c')
plt.title('Abuse Type Trends Over Years')
plt.xlabel('Year')
plt.ylabel('Number of Cases')
plt.tight_layout()
plt.savefig('../charts/Stacked_Abuse_Trend.png')
plt.show()
