import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Group and sum occurrences by abuse type
combined_df = pd.read_csv('../data/combined_abuse_data.csv')

plt.figure(figsize=(10, 6))
sns.boxplot(data=combined_df, x='age_group', y='data', palette='Set2')
plt.title('Victim Count Distribution by Age Group')
plt.xlabel('Age Group')
plt.ylabel('Number of Victims')
plt.tight_layout()
plt.savefig('../charts/Victim_Boxplot_Age.png')
plt.show()
