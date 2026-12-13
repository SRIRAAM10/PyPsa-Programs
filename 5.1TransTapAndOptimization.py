import pypsa
import pandas as pd
import numpy as np
grid=pypsa.Network(name="Grid")
grid.add("Bus","MV Bus",v_nom=20)
grid.add("Bus","LV1 Bus",v_nom=0.4)
grid.add("Bus","LV2 Bus",v_nom =0.4)
grid.add("Transformer","MV-LV Trans",type="0.4 MVA 20/0.4 kV",
         bus0="MV Bus",
         bus1="LV1 Bus",
         )
grid.add("Line",
         "LV Cable",
         type= "NAYY 4x50 SE",
         bus0="LV1 Bus",
         bus1="LV2 Bus",
         length=0.1)
grid.add("Generator","Gen1",bus="MV Bus",control="Slack",
         marginal_cost=10,v_mag_pu_set=1.01)
grid.add("Load","LV Load",bus="LV2 Bus",p_set=0.1,
         q_set=0.05)
def load_flow():
    grid.lpf()
    grid.pf(use_seed=True)
    
    return pd.DataFrame({
        "Voltage Angles": grid.buses_t.v_ang.loc["now"]*(180/np.pi),
        "Voltage Mag": grid.buses_t.v_mag_pu.loc["now"]})
print(load_flow())
# Changing tap for 1
# grid.transformers.tap_position=2

# Modification and optimization
new_trafo_lv_tap=grid.transformer_types.loc[["0.4 MVA 20/0.4 kV"]]
new_trafo_lv_tap.index=["New Trafo"]
new_trafo_lv_tap.tap_side = 1
new_trafo_lv_tap.T
grid.transformer_types=pd.concat([grid.transformer_types,new_trafo_lv_tap])
grid.transformer_type="New Trafo"
grid.transformers.tap_position=2
print(grid.transformer_types.index)
print(grid.transformer_types.index.name)

print(grid.transformers.type)

print(grid.transformer_types)
# Giving index name
grid.transformer_types.index.name = "name"
# Changing Tap to -2
new_trafo_lv_tap.T
grid.transformers.tap_position=-2
grid.generators.p_nom=1 
grid.lines.s_nom=1
grid.optimize()
pd.DataFrame(
    {
    "Voltage Angles": grid.buses_t.v_ang.loc["now"]*(180/np.pi),
    "Voltage Mag": grid.buses_t.v_mag_pu.loc["now"]}
    )
