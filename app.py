# we will often times use an app.py instead of a workbook so here is just a placeholder for that kind of file as well!
#This is not something I will be needed here; previous code attemps
"""gdf_streetlights_alt['longitude'] = gdf_streetlights_alt.geometry.x
gdf_streetlights_alt['latitude'] = gdf_streetlights_alt.geometry.y

interactive_map = alt.Chart(gdf_streetlights_alt).mark_circle(
    size=20, color='red').encode(
        longitude="longitude:Q", latitude="latitude:Q",tooltip=["longitude:Q", "latitude:Q"]).properties(
            width=700, height=500, title="The Streetlights that are in Champaign, IL").interactive()

st.altair_chart(interactive_map, use_container_width=True)

dropdown = alt.binding_select(
    options=gdf['Luminaire_Type'].unique().tolist(),
    name='Luminaire Type: ')

selection = alt.selection_point(
    fields=['Luminaire_Type'],
    bind=dropdown)

chart = alt.Chart(gdf).mark_circle(size=30).encode(
    longitude='geometry.x:Q',
    latitude='geometry.y:Q',
    color='Luminaire_Type:N').add_params(selection).transform_filter(selection).properties(
    width=600,
    height=600
).interactive()

chart


@ipywidgets.interact(btype=gdf_streetlights['Luminaire_Type'].unique())
def make_plot(btype):
    gdf_streetlights_selected = gdf_streetlights[gdf_streetlights['Luminaire_Type']==btype]
    
    figInteractive, axInteractive = plt.subplots(figsize=(10,10))
    gdf_streetlights.plot(ax=axInteractive, alpha=0.5)
    gdf_streetlights_selected.to_crs(epsg=3857).plot(ax=axInteractive, column='Luminaire_Type', cmap='rainbow')
    
    ax.set_xlim(-9.824e6, -9.821e6)
    ax.set_ylim(4.88e6, 4.884e6)
    
    ctx.add_basemap(ax=axInteractive, source=ctx.providers.OpenStreetMap.HOT)
    plt.show()
#st.pyplot(make_plot)
"""

#Streamlit
import streamlit as st

#Introduction Header
st.header("Geographical Data of Streetlights in Champaign, IL")
st.subheader("An analysis on the safety here in Champaign when it comes to traveling on foot at night.")
st.caption("By: Suchy Li")

#The imports for this code (some may not be used)
import geopandas
import geodatasets
import matplotlib.pyplot as plt
import contextily as ctx
import ipywidgets
import json

import altair as alt
from vega_datasets import data

#The urls to the dataset link
url_sidewalks = geopandas.read_file('https://gisportal.champaignil.gov/ms/rest/services/Open_Data/Open_Data/MapServer/33/query?outFields=*&where=1%3D1&f=geojson')
url_streetlights = geopandas.read_file('https://gisportal.champaignil.gov/ms/rest/services/Open_Data/Open_Data/MapServer/34/query?outFields=*&where=1%3D1&f=geojson')

#Easier access
gdf_sidewalks = url_sidewalks
gdf_streetlights = url_streetlights

#The plots that serves as contextual visualization
#No.1 - For the sidewalks
fig1, ax1 = plt.subplots(figsize = (10,10))
gdf_sidewalks.plot(ax=ax1, color='blue', linewidth=0.8)
ax1.set_title("Figure 1 - Sidewalks in Champaign")
st.pyplot(fig1)
st.markdown("""This visualization here displays 
            the sidewalks that are present all in the city 
            of Champaign.""")

#No. 2 - For the streetlights
fig2, ax2 = plt.subplots(figsize=(10,10))
gdf_streetlights.plot(ax=ax2, color="red", linewidth=0.8)
ax2.set_title("Figure 2 - Streetlights in Champaign")
st.pyplot(fig2)
st.markdown("""This visualization here displays the streetlights that are present all in the city of Champaign. 
            Unlike the sidewalks, this one is the clusters that 
            shows where the streetlights are present in Champaign.""")

st.header("Background")
st.caption("Explaining the purpose of these visualizations.")
st.markdown("""The purpose of this dataset (and subsequently the visualizations that were created) is meant to
            show interest in how safe it is to travel at night. Due to the city of Champaign being part of 
            the University of Illinois Urbana-Champaign, there are many students (a large majority, in fact) who do various
            activities at night. Be it walking, jogging, going to an event, carrying groceries, etc., there are many things 
            students do at night. The above two visualizations (Figures 1 and 2) are meant to show the available paths that are
            available to walk on (not roads or patches of grass that can be considered as less safe) and the number of streetlights
            that can help with shining in the night. 
            In other words, Figure 1 and Figure 2 serve as a visualization to show where the
            sidewalks (safe paths to walk on) and streetlights (light sources for people to see at night) are in Champaign.""")

st.header("The Maps Below")
st.caption("A quick explaination of the Interactive Map")
st.markdown("""Below is a map with interactive features to show where the sidewalks and streetlights are in terms of overlapping with one another. 
            With the streetlights in mind, the streetlight is the main interactivity because of the need to determine
            the light fixture in the streets and sidewalks, hence the focus on luminaire type.
            A luminaire is "a complete lighting device consisting of 
            a light source and ballast," which is a "device used with an electric-discharge lamp to provide the necessary
            circuit conditions (voltage, current, and wave form) for starting and operating" (Illuminating Engineering Society). 
            There is the option to choose the Luminaire type below in the dropdown box.""")
#Ineractive feature of the map
st.header("The Interactive Map of Champaign, IL")

#gdf_streetlights.columns, just to show the columns

#Have to convert the below code as Altair
# I had assisted with an LLM
gdf_streetlights_alt = gdf_streetlights.to_crs(epsg=4326)
gdf_sidewalks_alt = gdf_sidewalks.to_crs(epsg=4326)

g_json = gdf_streetlights_alt.__geo_interface__

luminaires = gdf_streetlights_alt["Luminaire_Type"].unique().tolist()
luminarie_dropdown_options = alt.binding_select(options=luminaires, name="Luminaire Types:")

luminaire_select = alt.selection_point(fields=['Luminaire_Type'], 
                                          bind=luminarie_dropdown_options, 
                                          value=[{"Luminaire_Type":luminaires[0]}])

data_streetlights = gdf_streetlights_alt.drop(columns='geometry').copy()

data_sidewalks = gdf_sidewalks_alt.copy()

data_sidewalks['geometry'] = data_sidewalks.geometry.apply(lambda geom: geom.__geo_interface__)


data_streetlights['longitude'] = gdf_streetlights_alt.geometry.centroid.x
data_streetlights['latitude'] = gdf_streetlights_alt.geometry.centroid.y

background_streetlights = alt.Chart(data_streetlights).mark_circle(size=15, opacity=0.2, color='gray').encode(
    longitude='longitude:Q', latitude='latitude:Q')

background_sidewalks = alt.Chart(alt.Data(values=gdf_sidewalks_alt.__geo_interface__["features"])).mark_geoshape(
    fill='lightblue', stroke='blue', strokeWidth=1, opacity=0.6)

selection_streetlights = alt.Chart(data_streetlights).mark_circle(size=30, opacity=0.9).encode(
    longitude='longitude:Q', latitude='latitude:Q', color=alt.Color('Luminaire_Type:N',
                                                                    scale=alt.Scale(scheme='rainbow'),
                                                                    legend=None),
    tooltip=['Luminaire_Type:N']).transform_filter(luminaire_select)

chart_lum_streetlights = alt.layer(background_streetlights, background_sidewalks, selection_streetlights).add_params(
    luminaire_select).properties(width=700, height=700, title='Luminaire Types in the Streetlights of Champaign').interactive()

chart_lum_streetlights
#st.alt_chart(chart_lum_streetlights, user_container_width=True)

st.header("Luminaire Explaination")
st.caption("A Better Analysis on Luminaire types in Streetlights")
st.markdown("""Luminaires are important for streetlights to operate, providing light sources for people traveling at night.
            It is important to ensure that these streetlights are built to last, are efficient, 
            and are built to last outside in various types of weather. Therefore, the design and shape of the 
            streetlights come to mind, which play an important role in taking the various considerations of streetlights 
            into account. For city workers and electricians, maintaining streetlights in the 
            public is crucial in keeping traveling people safe at night. The types of Luminaires that are in the dataset are:""")
st.markdown("""
            - Cobra: A streetlight in a shape of a cobra hood that is meant to provide equal amount of lighting to both drivers and person on foot.
            - Globe: A streetlight with a spherical shape mounted on the top of a pole that is meant to provide light in multiple directions. Often used in parks.
            - Teardrop: A streetlight with a water droplet shape usually in a high pole with a downward position, usually having the light face downward and light up the surrounding area.
            - Null: No specific form of streetlights that are either CObra, Globe, or Teardrop.
            - Cobra/Globe: A combination of a Cobra and Globe streetlight design.
            - Cobra/Teardrop: A combination of a Cobra and Teardrop design.
            """)
            
st.markdown("""
            In summary, luminaires are fundamental to what is needed in a streetlight, as they are crucial for providing light
             at night. City workers and electricians are often interacting with streetlights in terms of maintenance, 
             and knowing where the streetlights are
             and their luminaire type can be beneficial to providing Champaign with proper night safety.""")
             
#The citations of the data sources that are used (the end portion)
st.header("Sources")
st.subheader("The references and links that are used throughout this report:")

st.markdown("""
            * City of Champaign GIS Main Webpage
(https://gis-cityofchampaign.opendata.arcgis.com/)""")

st.markdown("""
            * City of Champaign GIS Transporation and Infrastructure category:
(https://gis-cityofchampaign.opendata.arcgis.com/search?tags=transportation) 
            """)

st.markdown("""
            * Main datasoure:
                - Sidewalks' geo dataset: https://gis-cityofchampaign.opendata.arcgis.com/datasets/4df53b3f064f4f8bbbc3368e3f1070d4/explore?location=40.121050%2C-88.279200%2C12
                - Streetlights geo dataset: https://gis-cityofchampaign.opendata.arcgis.com/datasets/e7aaa7626af546a28f5fe0639e2ce7b2/explore?location=40.112382%2C-88.272814%2C12
            """)

st.markdown("""
            Citations:
                - Street lighting luminaire - illuminating engineering society. (n.d.). https://ies.org/definitions/street-lighting-luminaire/ 
                - Ballast - Illuminating Engineering Society. (n.d.-a). https://ies.org/definitions/ballast/ 
            """)
#Columns


#Notes to the porfessor and TAs:
# Throughout this project, I have used various external resources to help aid me in this poject.
# The resources includes class notes, homeworks, labs, documentations, internet search, and LLM (specifically ChatGPT)
# This is to the link to the resources:
#      https://docs.streamlit.io/develop/concepts/design/charts
#      https://altair-viz.github.io/user_guide/generated/api/altair.selection_point.html#altair.selection_point
#      https://altair-viz.github.io/user_guide/generated/api/altair.binding_select.html
#      https://altair-viz.github.io/gallery/index.html#example-gallery
#      Homework 4
#      Lab 7
#      https://github.com/UIUC-iSchool-DataViz/is445_bcu_fall2026/blob/main/week10//prep_script_week10.py
#      Prep Notebook, Week 11
#      Starting Vega-lite and Altair, Prep notebook
#      https://aayush19.medium.com/creating-interactive-maps-with-altair-a-step-by-step-guide-e2e7607cb6aa
#      https://chatgpt.com/
#           I used ChatGPT to help me assist with the code and work in combination with all the resources above. The command line I used are:
#                   What is some example code that you can show me to generate an interactive map suited for Altair?
#                   How can I convert a ipywidget interactive code to Altair?
#                   How do I change the background to merge with the sidewalk?