import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
# nos=np.array([1,2,3,4,5])*2
# marks=np.array([98,97,90,75,32])
# plt.scatter(nos,marks)
# plt.plot(nos,marks)
# plt.show()
# A=np.array([[1,2,3],[5,6,8],[10,12,17]])
# print(np.linalg.det(A))
# print(np.linalg.inv(A))
# A=np.array([[1,2],[3,4]])
# B=np.array([12,24])
# print(np.linalg.solve(A, B))
# x=0.5
# print(np.sin(x))
# xr=np.linspace(0,5,100)
# yr=np.sin(xr)
# plt.plot(xr,yr)
# plt.grid()
# plt.show()
Table=pd.DataFrame ()
Table["Source"]=["Solar","Wind"]
Table["Installed"]=["Yes","No"]
Table["Energy"]=[10,20]
print(Table)
Table.plot()
plt.grid()
plt.show()