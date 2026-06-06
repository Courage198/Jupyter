import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# load data
df = pd.read_excel('all_recs.xlsx')

# check what we have
print(df.shape)
print(df.columns.tolist())
print(df.head())
