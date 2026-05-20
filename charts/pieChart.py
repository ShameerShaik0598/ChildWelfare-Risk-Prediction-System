import pandas as pd
import matplotlib.pyplot as plt

# Group and sum occurrences by abuse type
combined_df = pd.read_csv('../data/combined_abuse_data.csv')

age_group_dist = combined_df.groupby('age_group')['data'].sum()

plt.figure(figsize=(8, 8))
plt.pie(age_group_dist, labels=age_group_dist.index, autopct='%1.1f%%', startangle=140)
plt.title('Victims Distribution by Age Group')
plt.tight_layout()
plt.savefig('../charts/Victims_By_AgeGroup.png')
plt.show()
