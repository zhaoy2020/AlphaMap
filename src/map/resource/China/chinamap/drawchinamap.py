#!/usr/bin/env python3
import matplotlib.pyplot as plt
import cartopy.io.shapereader as shpreader
import cartopy.crs as ccrs

def getchinamap(ax):
    #China.shp中的数据源：自然资源部 国家基础地理信息中心
    #全国地理信息资源目录服务系统https://www.webmap.cn/
    #审图号：GS（2016）2556号
    #该数据可用于绘制地图，满足审图要求
    shp = shpreader.Reader('China.shp')
    for x in shp.records():
        name = x.attributes['Name']
        if name == 'Disputed_Boundary':
            #与塔吉克斯坦争议边界为虚线，内陆边界粗于海岸线
            ax.add_geometries(x.geometry,ccrs.PlateCarree(),
                    facecolor='none',edgecolor='k',linestyle='--',
                    linewidth=1)
        elif name == 'Inland_Boundary':
            #内陆边界粗于海岸线
            ax.add_geometries(x.geometry,ccrs.PlateCarree(),
                    facecolor='none',edgecolor='k',linestyle='-',
                    linewidth=1)
        else:
            #海岸线的粗线要区分于内陆边界
            #岛屿应要包括曾母暗沙、赤尾屿、钓鱼岛、东沙群岛等
            ax.add_geometries(x.geometry,ccrs.PlateCarree(),
                    facecolor='none',edgecolor='k',linestyle='-',
                    linewidth=0.5)

if __name__=='__main__':
    fig = plt.figure(figsize=(11,8.5))
    ax = fig.add_subplot(1,1,1,projection=ccrs.PlateCarree())
    getchinamap(ax)
    ax.set_extent([70,140,0,60],ccrs.PlateCarree())
    fig.savefig('China.png',dpi=300,format='png',bbox_inches='tight')
    plt.show()

