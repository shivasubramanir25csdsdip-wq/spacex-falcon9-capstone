from pathlib import Path
import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px
DATA=Path(__file__).resolve().parents[1]/"data"/"spacex_launch_dash.csv"
df=pd.read_csv(DATA)
app=Dash(__name__)
sites=sorted(df["Launch Site"].unique())
app.layout=html.Div([
 html.H1("SpaceX Falcon 9 Landing Analysis"),
 html.P("Filter historical launches by site and payload mass."),
 dcc.Dropdown(id="site",options=[{"label":"All sites","value":"ALL"}]+[{"label":s,"value":s} for s in sites],value="ALL",clearable=False),
 dcc.RangeSlider(id="mass",min=0,max=int(df["Payload Mass (kg)"].max()),step=100,value=[0,int(df["Payload Mass (kg)"].max())]),
 dcc.Graph(id="outcomes"),dcc.Graph(id="payload")
])
@app.callback(Output("outcomes","figure"),Output("payload","figure"),Input("site","value"),Input("mass","value"))
def update(site,mass):
 d=df[df["Payload Mass (kg)"].between(mass[0],mass[1])]
 if site!="ALL": d=d[d["Launch Site"]==site]
 d=d.copy(); d["Outcome"]=d["class"].map({0:"Unsuccessful",1:"Successful"})
 fig1=px.pie(d,names="Outcome",title="Landing outcomes",hole=.35)
 fig2=px.scatter(d,x="Flight Number",y="Payload Mass (kg)",color="Outcome",hover_data=["Booster Version"],title="Payload mass by flight")
 return fig1,fig2
if __name__=="__main__": app.run(debug=True)
