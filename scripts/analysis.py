import pandas as pd

data = {
    'Name': ['A','B','C'],
    'Sales': [100,200,150]
}

df = pd.DataFrame(data)

print('Total Sales:', df['Sales'].sum())
print('Average Sales:', df['Sales'].mean())
