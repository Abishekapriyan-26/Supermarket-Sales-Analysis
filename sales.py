import pandas as pd
import matplotlib.pyplot as plt
d=pd.read_csv("sales.csv")
d["Revenue"]=d.Quantity*d.UnitPrice
print("Total revenue:",d.Revenue.sum())
print(d.groupby("Product").Revenue.sum())
d.groupby("Product").Revenue.sum().plot.bar()
plt.tight_layout()
plt.savefig("sales.png")
