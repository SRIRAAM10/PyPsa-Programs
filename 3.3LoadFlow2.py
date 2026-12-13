import pypsa
import numpy as np
import pandas as pd
grid=pypsa.Network(name="Grid")
n_buses=3
for i in range(n_buses):
    grid.add("Bus",f"Bus_P{i}",v_nom=20)
# Creating lines
for i in range(n_buses):
    grid.add("Line",f"Line_P{i}",bus0=f"Bus_P{i}",
             bus1="Bus_P{}".format((i+1)%n_buses),x=0.1,r=0.01,)
# creating gen
grid.add("Generator","Gen1",bus="Bus_P0",p_set=100,control="PQ")
# Add load
grid.add("Load","Load_1",bus="Bus_P1",p_set=95)
# print(grid)

def load_flow():
    grid.lpf()
    grid.pf()
    return pd.DataFrame({
        "Voltage Angle": grid.buses_t.v_ang.loc["now"]*180/(np.pi),
        "Voltage Mag" : grid.buses_t.v_mag_pu.loc["now"]
        })
print(grid.lines_t.p0)
print(load_flow())
