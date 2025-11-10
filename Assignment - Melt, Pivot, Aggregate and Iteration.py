'''
Connect to dataset on ucimlrepo. Note, ucimlrepo must be installed (pip install ucimlrepo)
'''

from ucimlrepo import fetch_ucirepo 
  
# fetch dataset 
diabetes_130_us_hospitals_for_years_1999_2008 = fetch_ucirepo(id=296) 
  
# data (as pandas dataframes) 
x = diabetes_130_us_hospitals_for_years_1999_2008.data.features 
y = diabetes_130_us_hospitals_for_years_1999_2008.data.targets 

'''
Start of melt function
'''

melt = x.melt(id_vars = ['race', 'age'], value_vars = ['gender'])
print(f'\033[1;4mMelt Example:\033[0m \n{melt}\n')

'''
Start of pivot function
'''

pivot = x.reset_index().pivot(index = 'index', columns = 'gender', values = 'time_in_hospital')
print(f'\033[1;4mPivot Example:\033[0m \n{pivot}\n')

'''
Start of aggregate function
'''

aggregate = pivot.agg({
    'Female' : ['count', 'mean', 'min', 'max'], 
    'Male' : ['count', 'mean', 'min', 'max'], 
    'Unknown/Invalid' : ['count', 'mean', 'min', 'max']
})
print(f'\033[1;4mAggregate Example:\033[0m \n{aggregate}\n')

'''
Start of Group By function
'''

print(f'\033[1;4mGroup By Example:\033[0m')
print(f'count by {x.groupby(['gender'])['time_in_hospital'].count()} \n')
print(f'mean by {x.groupby(['gender'])['time_in_hospital'].mean()} \n')
print(f'min by {x.groupby(['gender'])['time_in_hospital'].min()} \n')
print(f'max by {x.groupby(['gender'])['time_in_hospital'].max()} \n')

'''
Start of Iteration function
'''

print(f'\033[1;4mIteration Example:\033[0m')
for key,value in aggregate.items():
    print(key,value)
