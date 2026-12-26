import csv
import pandas as pd
import numpy as np
df=pd.read_csv("day02_usage.csv")
col=['Chat','Video','Study','Games']
l=df[col].to_numpy()
print(l.shape)
print(l.sum(axis=0))
sum_acrossr=l.sum(axis=1)
print(l.mean(axis=0))
print(l.mean(axis=1))
print(l.max(axis=0))
print(l.max(axis=1))
print(l.min(axis=0))
print(l.min(axis=1))
name=np.array(col)
l1=l.argmax(axis=1)
print(l1)
winners=name[l1]
print(winners)
val,counts=np.unique(winners,return_counts=True)
print(val,counts)
d=dict(zip(val,counts.tolist())).items()
print(d,sep='\n')
sum_acrossr=l.sum(axis=1)
print(sum_acrossr)
sum_acrossr=sum_acrossr[:,None]
percentages=l/sum_acrossr*100
print(np.round(percentages.mean(axis=0),1))
max=l.max(axis=0)
print(max.shape)
scale=l/max
print(scale)
weekend_mask=((df['Day']%6==0) | (df['Day']%7==0))
print(np.round(l[weekend_mask].mean(axis=0),1))
print(np.round(l[~weekend_mask].mean(axis=0),1))
