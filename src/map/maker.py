import matplotlib.pyplot as plt 
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from cartopy.io.shapereader import Reader

import geopandas as gpd 


def get_china_shapefile(map_name: str = 'all') -> str or dict:
    '''Get the shapefile path for the specified map name.
    Args:
        map_name (str): The name of the map. Options are 'china', 'simple_china', 'nine_dots', or 'all'.
    Returns:
        str or dict: The path to the shapefile for the specified map, or a dictionary of all map names and their corresponding shapefile paths if 'all' is specified.
    '''

    if map_name == 'china':
        return "./resource/China/chinamap/China.shp"

    elif map_name == 'simple_china':
        return "./resource/China/chinamap/simple_china.shp"

    elif map_name == 'nine_dots':
        return "./resource/China/chinamap/nine_dots.shp"

    elif map_name == 'all':
        return {
            'china': "./resource/China/chinamap/China.shp",
            'simple_china': "./resource/China/chinamap/simple_china.shp",
            'nine_dots': "./resource/China/chinamap/nine_dots.shp"
        }

    else:
        raise ValueError(f"Unsupported map name: {map_name}")
    

def get_china_geojson(map_name: str = 'all') -> str or dict:
    '''Get the GeoJSON path for the specified map name.
    Args:
        map_name: str, province, city, county, or all
    Returns:
        str or dict: The path to the GeoJSON file for the specified map, or a dictionary of all map names and their corresponding GeoJSON paths if 'all' is specified.
    '''

    if map_name == 'province':
        return "./resource/China/tianditu/China_province.geojson"

    elif map_name == 'city':
        return "./resource/China/tianditu/China_city.geojson"

    elif map_name == 'county':
        return "./resource/China/tianditu/China_county.geojson"

    elif map_name == 'all':
        return {
            'province': "./resource/China/tianditu/China_province.geojson",
            'city': "./resource/China/tianditu/China_city.geojson",
            'county': "./resource/China/tianditu/China_county.geojson"
        }

    else:
        raise ValueError(f"Unsupported map name: {map_name}")
    

class MapMaker:
    def __init__(self, shapefile_path):
        self.shapefile_path = shapefile_path
        self.map_data = gpd.read_file(shapefile_path)
        
        return None

    def plot_map(self, title="Map", figsize=(10, 10)):
        fig, ax = plt.subplots(layout='constrained', figsize=figsize, subplot_kw={'projection': ccrs.PlateCarree()})
        ax.set_title(title)
        ax.add_feature(cfeature.LAND)
        ax.add_feature(cfeature.OCEAN)
        ax.add_feature(cfeature.COASTLINE)
        ax.add_feature(cfeature.BORDERS, linestyle=':')
        
        self.map_data.plot(ax=ax, edgecolor='black', facecolor='lightgray')
        
        plt.show() 

        return fig, ax