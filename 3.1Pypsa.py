import pypsa
import pandas as pd
import numpy as np

print("PyPSA version:", pypsa.__version__)

grid = pypsa.Network()

print(grid)