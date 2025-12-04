# pd.merge(df1,df2,on="Col",how="type of join")
import pandas as pd

df_customer = pd.DataFrame({
    'Id' : [1,2,3],
    'Name' : ['abc','xyz','pqr'], 
})

df_orders = pd.DataFrame({
    'Id' : [1,2,4],
    'OrderAmount' : [250,450,350]
})

#merge
# df_merged = pd.merge(df_customer,df_orders,on="Id",how='inner')
df_merged = pd.merge(df_customer,df_orders,on="Id",how='outer')
print(df_merged)