#import all packages and set plots to be embedded inline

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sb

# %matplotlib inline

#Load the data and assign columns

results = pd.read_csv ("/content/results.csv", names = ['result_id', 'race_id', 'driver_id', 'constructor_id', 'number', 'grid', 'position', 'position_text', 'position_order', 'points', 'laps', 'time', 'milliseconds', 'fastest_lap', 'rank', 'fastest_lap_time', 'fastest_lap_speed', 'status_id'], header = None)
races = pd.read_csv ("/content/races.csv", names = ['race_id', 'year', 'round', 'circuit_id', 'name', 'date', 'time', 'url'], header = None)
drivers = pd.read_csv ("/content/driver.csv", names = ['driver_id', 'driver_ref', 'number', 'code', 'forename', 'surname', 'dob', 'nationality', 'url'], header = None)
constructors= pd.read_csv ("/content/constructors.csv", names = ['constructor_id', 'constructor_ref', 'name', 'nationality', 'url'], header = None)

#merge datasets

df = results.merge(races[['race_id', 'year', 'name', 'round']], on = 'race_id', how = 'left' )
df = df.merge(drivers[['driver_id', 'driver_ref', 'nationality']], on = 'driver_id', how = 'left')
df = df.merge(constructors[['constructor_id', 'name', 'nationality']], on = 'constructor_id', how = 'left')

#Drop columns

df.drop(['number','position', 'position_text','laps', 'fastest_lap', 'status_id', 'result_id', 'race_id', 'driver_id', 'constructor_id'], axis = 1, inplace = True)

#Rename columns

df.rename(columns = {'rank' : 'fastest_lap_rank', 'name_x':'gp_name', 'nationality_x':'driver_nationality', 'name_y':'constructor_name', 'nationality_y': 'constructor_nationality', 'driver_ref':'driver'}, inplace = True)

#Rearrange

df = df[['year', 'gp_name', 'round', 'driver', 'constructor_name', 'grid', 'position_order', 'points', 'time', 'milliseconds', 'fastest_lap_rank', 'fastest_lap_time', 'fastest_lap_speed', 'driver_nationality', 'constructor_nationality']]

#Drop season 2019

df = df[df['year']!=2019]

#Sort values

df = df.sort_values(by=['year', 'round', 'position_order'], ascending=[False, True, True])

#Replace \N values in time column

df.time.replace('\\N', np.nan, inplace=True)
df.milliseconds.replace('\\N', np.nan, inplace=True)
df.fastest_lap_rank.replace('\\N', np.nan, inplace=True)
df.fastest_lap_time.replace('\\N', np.nan, inplace=True)
df.fastest_lap_speed.replace('\\N', np.nan, inplace=True)

#change datatype

df.fastest_lap_speed = df.fastest_lap_speed.astype(float)
df.fastest_lap_rank = df.fastest_lap_rank.astype(float)
df.milliseconds = df.milliseconds.astype(float)

#reset index

df.reset_index(drop=True, inplace=True)

#shape

print(df.shape)

#info

df.info()

df.head()

sb.set_palette('Set3')
plt.rcParams['figure.figsize']=10,6

#GP winners

driver_winner = df.loc[df['position_order']==1].groupby('driver')['position_order'].count().sort_values(ascending=False).to_frame().reset_index()

#Barplot

sb.barplot(data=driver_winner, y = 'driver', x = 'position_order', color='green', alpha = 0.8)
plt.title('Most GP winners in F1')
plt.ylabel('Driver Name')
plt.xlabel('Number of GP wins')
plt.yticks([])

#create new dataframe of top 10 GP winners
top10Drivers = driver_winner.head(10)

print(top10Drivers)

#Top 10 drivers plot

sb.barplot(data = top10Drivers, y = 'driver', x = 'position_order', color='blue', alpha = 0.8, linewidth = .8, edgecolor = 'black')
plt.title('Most GP Winners in F1')
plt.ylabel('Driver Name')
plt.xlabel('Number of GP wins')

#GP constructor winners

constructor_winner = df.loc[df['position_order']==1].groupby('constructor_name')['position_order'].count().sort_values(ascending=False).to_frame().reset_index()

#Barplot

sb.barplot(data=constructor_winner, y = 'constructor_name', x = 'position_order', color='pink', alpha = 0.8, linewidth = .8, edgecolor = 'black')
plt.title('Most GP wins for constructors')
plt.ylabel('Constructor Name')
plt.xlabel('Number of GP wins')
plt.yticks([])

#top 10 GP constructor winners
top10Constructor = constructor_winner.head(10)

print(top10Constructor)

#Top 10 drivers plot

sb.barplot(data = top10Constructor, y = 'constructor_name', x = 'position_order', color='red', alpha = 0.8, linewidth = .8, edgecolor = 'black')
plt.title('Most GP Constructor Winners in F1')
plt.ylabel('Constructor Name')
plt.xlabel('Number of GP wins')

df_no_zero = df[df['grid'] != 0 ]

#create a plot
plt.figure(figsize= [12, 7])
sb.regplot(data = df_no_zero, y = 'position_order', x = 'grid', x_jitter= 0.3, y_jitter= 0.3, scatter_kws= {'alpha' : 1/5});
plt.title('Starting position vs Finish place')
plt.ylabel('Finish Place')
plt.xlabel('Starting position')

# create new data frame for seasons 2004 onwards

df_speed = df[df['year'] >= 2004]
df_group_speed = df_speed.groupby(['gp_name', 'year'])['fastest_lap_speed'].mean().to_frame().reset_index()

# create a facetgrid
g = sb.FacetGrid(data=df_group_speed, col = 'gp_name',
                 col_wrap = 5)
g.map(plt.scatter, 'year', 'fastest_lap_speed', alpha = 0.8, linewidth = .8, edgecolor = 'black', s = 100)
g.set_titles('{col_name}')
g.set_xlabels('Year')
g.set_ylabels('Average fastest speed (km/h)')
plt.subplots_adjust(top=0.92)
g.fig.suptitle('Average speed amongst all teams during the fastest lap at individuals GPs')