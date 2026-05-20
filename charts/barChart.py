import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Group and sum occurrences by abuse type
combined_df = pd.read_csv('../data/combined_abuse_data.csv')
abuse_by_type = combined_df.groupby('abuse_type')['occurences'].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(x=abuse_by_type.values, y=abuse_by_type.index, palette='viridis')
plt.title('Total Abuse Cases by Type')
plt.xlabel('Number of Cases')
plt.ylabel('Abuse Type')
plt.tight_layout()
plt.savefig('../charts/Abuse_By_Type.png')
plt.show()
