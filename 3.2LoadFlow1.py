import pypsa
import pandas as pd
import numpy as np
# create network
grid=pypsa.Network(name ="Grid")
# Add Buses
grid.add(class_name="Bus",name="LV_1",
         v_nom=0.4)
grid.add(class_name="Bus",name="LV_2",
         v_nom=0.4)
grid.add(class_name="Bus",name="MV_1",
         v_nom=20)
# Add Line
grid.add(class_name="Line",name="Line #2",
        bus0="LV_1",
        bus1="LV_2",
        x=0.2,
        r=0.02)
# Add Transformer

grid.add(class_name="Transformer",
         name="MV_LV",
         type="0.63 MVA 20/0.4 kV",
         bus0="MV_1",
         bus1="LV_2")

# Add Generator
grid.add(class_name="Generator",
         name="External Grid",
         bus="MV_1",
         p_set=0.1,
         q_set=0.05,
         control="Slack")
# Add Load
grid.add(class_name="Load",
        
         name="Load1",
         bus="MV_1",
         p_set=0.1,
         q_set=0.05)
def load_flow():
    grid.lpf()
    grid.pf()
    return pd.DataFrame({
        "Voltage_angle": grid.buses_t.v_ang.loc["now"]*180/np.pi,
        "Voltage_Mag": grid.buses_t.v_mag_pu.loc["now"]
        })
print(load_flow())