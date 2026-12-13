import pypsa 
import pandas as pd
import numpy as np

# Create Network

grid=pypsa.Network(name="Grid")
nbus=7
for i in range(nbus):
    grid.add("Bus",f"Bus_P{i}",v_nom=110)
    
for i in range(nbus):
    grid.add("Line",f"Line_P{i}",bus0=f"Bus_P{i}",
             bus1="Bus_P{}".format((i+1)%nbus),
             r=0.03,
             x=0.3)
grid.add("Generator","Slack Gen",bus="Bus_P0",p_set=0,control="Slack")
grid.add("Generator","Gen 1",bus="Bus_P2",p_set=100,control="PV")
grid.add("Load","Load1",bus="Bus_P5",p_set=85,q_set=40)
print(grid)
def load_flow():
    grid.lpf()
    grid.pf()
    return pd.DataFrame({
        "Voltage Angle": grid.buses_t.v_ang.loc["now"]*180/(np.pi),
        "Voltage Mag" : grid.buses_t.v_mag_pu.loc["now"],
        "Active Power" : grid.lines_t.p0.loc["now"],
        "Reactive Power": grid.lines_t.q0.loc["now"],
        
        })

print(grid.lines_t.p0)
print(load_flow())
grid.lines_t.s_max_pu
