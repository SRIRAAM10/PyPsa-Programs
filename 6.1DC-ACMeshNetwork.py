import pypsa
import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import cartopy.crs as ccrs

# Prepare Environment
plt.rc("figure",figsize=(8,8))
# get from default example
grid=pypsa.examples.ac_dc_meshed()
# Get lines
lines_current_type=grid.lines.bus0.map(grid.buses.carrier)
grid.plot(line_colors=lines_current_type.map(lambda ct: "red" if ct=="DC" else "blue"),
    title="Mixed AC(blue)-DC(red) Network",
    jitter=0.3)
plt.tight_layout()
grid.links.loc["Norwich converter","p_nom_extendable"]=False

grid.determine_network_topology()
grid.sub_networks["n_branches"]=[
    len(sn.branches()) for sn in grid.sub_networks.obj
    ]
grid.sub_networks["n_buses"]=[len(sn.buses()) for sn
                              in grid.sub_networks.obj]
grid.generators_t.p_max_pu.plot.area(subplots=True)
plt.tight_layout()
grid.optimize()
grid.objective
grid.objective+grid.objective.constants
grid.generators.p_nom_opt.div(1e3).plot.bar(ylabel="Gw", figsize= (8,3))
plt.tight_layout()
grid.generators.p.div(1e3).plot.area(ylabel="Gw")
plt.tight_layout()
grid.buses_t.marginal_price.mean(1).plot.area(figsize=(8,3),ylabel="Euro per Mwh")

