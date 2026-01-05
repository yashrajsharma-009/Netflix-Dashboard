import streamlit as st
import plotly.express as px
import pandas as pd
import plotly.graph_objects as go



st.title("Welcome Netflix")
file=st.file_uploader("Upload your csv file",type=['csv'])
if file:
    df=pd.read_csv(file)
    st.subheader("Data Preview")
    st.dataframe(df)

#Filter


st.sidebar.header('Filter options')

# filter
type = st.sidebar.multiselect('type',
                                options = df['type'].unique(),
                                default= df['type'].unique())

country = st.sidebar.multiselect(' country',
                                options = df['country'].unique(),
                                default= df['country'].unique())

filtered_df = df[
    (df['type'].isin(type))&
    (df['country'].isin(country))
 
]
#1 bar chart

fig =px.bar(filtered_df, x="rating",y="release_year",
            labels={"release_year" :"release_year"},
            title ="Bar chart of Released Year and Rating",hover_data=["release_year"],
            template="gridon",
            color='release_year',
            height=500)
st.plotly_chart(fig)

# line chart

sorted=df.sort_values('type')
fig=px.line(sorted,x='type',y='title',
            markers=True,
            title="Line chart of type and title")
st.plotly_chart(fig)

#3 Bar chart of top 8 
top8=df.sort_values('country',ascending=False).head(8)
fig=px.bar(top8,x='country',
           y=['show_id','type','title']) 
st.plotly_chart(fig)

#4 Pie Chart
fig =px.pie(filtered_df,names="country",values='release_year',
            color='duration',
            )
st.plotly_chart(fig)

#Histogram Chart
fig=px.histogram(filtered_df,x='duration',color='rating',
                 title='Histogram Chart')
st.plotly_chart(fig)

#5

fig=px.pie(filtered_df,names="rating",values="release_year",color='duration',title="Pie Chart",
           template='plotly_dark')
st.plotly_chart(fig)

#6 Scatter plott

fig=px.scatter(filtered_df,x='show_id',y='country')
st.plotly_chart(fig)

#7 sunburst Chart
data= dict(
    character=["Eve", "Cain", "Seth", "Enos", "Noam", "Abel", "Awan", "Enoch", "Azura"],
    parent=["", "Eve", "Eve", "Seth", "Seth", "Eve", "Eve", "Awan", "Eve" ],
    value=[10, 14, 12, 10, 2, 6, 6, 4, 4])

fig = px.sunburst(
    data,
    names='character',
    parents='parent',
    values='value',
)
st.plotly_chart(fig)

#8 
fig=go.Figure(data=[go.Sankey(
    node=dict(
        pad =15,
        thickness =20,
        line=dict(color="black",width=0.5),
    label=["s1","s3","s6","s14","s8","s9"],
    color="blue"
),
link=dict(
    source=[2020,2021,2022,2023,2024,2025,2026],
    target=[2,3,3,4,4,5],
    value=[8,4,2,5,6,4]
))])
fig.update_layout(title_text="Basic Sankey Chart",font_size=10)
st.plotly_chart(fig)

#9 Basic Chart
import plotly.graph_objects as go

fig = go.Figure(data=[go.Table(header=dict(values=['Show_id', 'Release year']),
                 cells=dict(values=[['s1','s2', 's3', 's4'], [1995, 1985, 1975, 1895]]))
                     ])
st.plotly_chart(fig)

#10
df=px.data.gapminder()
fig=px.area(filtered_df,x="year",y="pop",
            color="continent",line_group="country")
st.plotly_chart(fig)

#11 
fig = go.Figure(data=[go.Scatter(
    x=[1, 2, 3, 4], y=[10, 11, 12, 13],
    text=['A<br>size: 40', 'B<br>size: 60', 'C<br>size: 80', 'D<br>size: 100'],
    mode='markers',
    marker=dict(
        color=['rgb(93, 164, 214)', 'rgb(255, 144, 14)',  'rgb(44, 160, 101)', 'rgb(255, 65, 54)'],
        size=[40, 60, 80,100],
)
)])
st.plotly_chart(fig)

#12 

df = px.data.medals_long()

fig = px.scatter(filtered_df, y="nation", x="count", color="medal", symbol="medal")
fig.update_traces(marker_size=10)
st.plotly_chart(fig)