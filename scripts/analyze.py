import pandas as pd

# Load datasets
abuse_df = pd.read_csv('../data/Iowa_Child_Abuse_Occurrences_by_Year__County_and_Type_of_Abuse.csv')
victim_age_df = pd.read_excel('../data/IOWA_Children who are confirmed by child protective services as victims of maltreatment by age group.xlsx', engine='openpyxl')

# Quick check
# print(abuse_df.head())
# print(victim_age_df.head())

# print(abuse_df.info())
# print(abuse_df.isnull().sum())
#
# print(victim_age_df.info())
# print(victim_age_df.isnull().sum())


# print(abuse_df.duplicated().sum())
# print(victim_age_df.duplicated().sum())

abuse_df.columns = abuse_df.columns.str.strip().str.lower().str.replace(" ", "_")
victim_age_df.columns = victim_age_df.columns.str.strip().str.lower().str.replace(" ", "_")

abuse_df = abuse_df.rename(columns={'year': 'year'})
victim_age_df = victim_age_df.rename(columns={'timeframe': 'year'})


abuse_df['year'] = abuse_df['year'].astype(int)
victim_age_df['year'] = victim_age_df['year'].astype(int)


combined_df = pd.merge(abuse_df, victim_age_df, on='year', how='inner')  # Example only if 'year' is common

# print(combined_df.head())
# print(combined_df.head(3).to_string(index=False))

# View a summary of the merged dataset
# print(combined_df.info())
# print(combined_df.describe(include='all'))
# Check for duplicate rows
print("Total duplicates:", combined_df.duplicated().sum())

# Look for missing values in each column
print("Total Missing Values", combined_df.isnull().sum())
combined_df.to_csv('D:\CHILD WELFARE PROJECT\scripts\child_welfare.csv', index=False)

# combined_df.to_csv('../data/combined_abuse_data.csv', index=False)
