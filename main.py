import pandas as pd
groceries = pd.read_pickle('groceries_with_new_columns.pkl')
groceries.head(100)

groceries.loc[groceries['Low Inventory'] == 'Low Inventory']
# filter on low inventory
groceries[groceries['Low Inventory'] == 'Low Inventory']

# compare with .loc
groceries.loc[groceries['Low Inventory'] == 'Low Inventory', ['Price_Dollars', 'Inventory']]
# filter on the snacks subcategory
groceries[groceries.Subcategory == 'Snacks']
# check one value
groceries.Subcategory[15]
# strip then filter
groceries.Subcategory = groceries.Subcategory.str.strip()
# filter on low inventory snacks
mask = (groceries['Low Inventory'] == 'Low Inventory') & (groceries.Subcategory == 'Snacks')
groceries[mask]
# filter rows and columns
groceries.loc[mask, ['Subcategory', 'Item', 'Inventory']]
# filter on price
groceries.sort_values('Price_Dollars').head()
# filter on price descending
groceries.sort_values('Price_Dollars', ascending=False).head()
# sort on multiple columns
groceries.sort_values(['Subcategory', 'Price_Dollars']).head(10)
# chain on sort_values
groceries[groceries['Low Inventory'] == 'Low Inventory'].sort_values('Price_Dollars')
# group by category
groceries.groupby('Category')
# group by category and show total inventory
groceries.groupby('Category')['Inventory'].sum()
# group by category and unique items
groceries.groupby('Category')['Inventory'].count()
# group by category and subcategory and unique items
groceries.groupby(['Category', 'Subcategory'])['Inventory'].count().reset_index()
# group by category and subcategory and unique items
groceries.groupby(['Category', 'Subcategory'])['Inventory'].agg(['sum', 'count']).reset_index()
# group by category and show max priced item
groceries.groupby('Category')['Price_Dollars'].max().reset_index()
# group by category and show the item -- THIS IS INCORRECT!
groceries.groupby('Category')[['Item','Price_Dollars']].max()
# this is correct
(groceries[['Category', 'Item', 'Price_Dollars']]
 .sort_values('Price_Dollars', ascending=False)
 .groupby('Category').head(1))
groceries.head()
# create a bar chart
groceries.groupby('Subcategory')['Price_Dollars'].mean().plot.bar()

# create a horizontal bar chart
groceries.groupby('Subcategory')['Price_Dollars'].mean().plot.barh()
# create a horizontal bar chart with sorted values
groceries.groupby('Subcategory')['Price_Dollars'].mean().sort_values().plot.barh();
import pandas as pd

happiness = pd.read_csv('happiness_survey_data.csv')
happiness.head()
# create a line chart for Mexico's happiness scores
happiness[happiness.country_name == 'Mexico'].iloc[:, 1:3].plot.line(x='year', y='happiness_score');
