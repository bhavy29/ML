'''
vertically (row wise)
horizontally (cols wise)

pd.concate([df1,df2], axis=0,ignore_index=True)
                        |--> 0->row     |-->reset index 
                        |--> 1->col
                        
'''

import pandas as pd

df1 = pd.DataFrame({
    'Id':[1,2],
    'Name':['abc','xyz']
})

df2 = pd.DataFrame({
    'Id':[3,4],
    'Name':['ab','xy']
})

df_concate = pd.concat([df1,df2],axis=0,ignore_index=True)
print(df_concate)
print('------------------------------')
df_concate = pd.concat([df1,df2],axis=1,ignore_index=True)
print(df_concate)