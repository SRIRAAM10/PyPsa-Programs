import pypsa
import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import warnings
from shapely.errors import ShapelyDeprecationWarning
warnings.filterwarnings("ignore",category=ShapelyDeprecationWarning)
plt.rc("figure",figsize=(10,8))


# get from default example
grid=pypsa.examples.ac_dc_meshed()
grid.optimize()
gen=grid.generators.assign(g=grid.generators_t.p.mean()).groupby(["bus","carrier"]).g.sum()
grid.plot(
    bus_size=gen/5000,
    bus_colors={"gas":"indianred","wind": "midnightblue"},
    margin=0.5,
    flow="mean",
    line_widths=0.1,
    link_widths=0,
    )
plt.show()
grid.plot(
    bus_size=gen/5000,
    bus_colors={"gas":"indianred","wind": "midnightblue"},
    margin=0.5,
    flow="mean",
    line_widths=0.1,
    link_widths=0,
    projection=ccrs.EqualEarth(),
    color_geomap=True
    
    )
flow=pd.Series(10,index=grid.branches().index)
flow
# Replotting flow of network
grid.plot(
    bus_size=gen/5000,
    bus_colors={"gas":"indianred","wind": "midnightblue"},
    margin=0.5,
    flow=flow,
    line_widths=0.1,
    link_widths=0,
    projection=ccrs.EqualEarth(),
    color_geomap=True
    
    )
# Using panda multi series
collection=grid.plot(
    bus_size=gen/5000,
    bus_colors={"gas":"indianred","wind": "midnightblue"},
    margin=0.5,
    flow=flow,
    line_widths=2.7,
    link_widths=0,
    projection=ccrs.EqualEarth(),
    color_geomap=True,
    line_colors=grid.lines_t.p0.mean().abs()
    
    )
