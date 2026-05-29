import pandas as pd
mydataset = {
  'cars': ["BMW", "Volvo", "Ford"],
  'passings': [3, 7, 2]
}

myvar = pd.DataFrame(mydataset)
myvar1 = pd.Series([1,4,5],index = ['x','y','z'])
print(myvar)
print(myvar1)


data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

df = pd.DataFrame(data)

print(df) 

print(df.loc[0])

print(df.loc[[0, 1]])

myvar = pd.DataFrame(mydataset,index = ['i','j','k'])
print(myvar)


df = pd.read_csv('data.csv')

print(df.to_string()) 

print(pd.options.display.max_rows)

#cleaning

new_df = df.dropna()

print(new_df.to_string())

df['Date'] = pd.to_datetime(df['Date'], format='mixed')
print(df.to_string())

df.dropna(subset=['Date'], inplace = True)

df.loc[7,'Duration'] = 45

for x in df.index:
    if df.loc[x,'Duration'] > 120 :
        df.drop(x,inplace = True)
        
print(df.duplicated())

df.drop_duplicates(inplace = True)

print(df)

print(df.corr())
