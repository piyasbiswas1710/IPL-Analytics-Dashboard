import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

st.write('IPL dashboards')

ipl_match=pd.read_csv('IPL_Matches_2008_2022 (1).csv')
ipl_ball=pd.read_csv('IPL_Ball_by_Ball_2008_2022.csv')
ipl_merge=ipl_ball.merge(ipl_match,on='ID')


# Dashboard overview
col1,col2,col3=st.columns(3)
#  homepage with KPI cards
#  total matches
with col1:
    matches=ipl_match['ID'].shape[0]
    st.metric('Total Matches', matches)
# total runs
with col2:
    runs=ipl_ball.total_run.sum()
    st.metric('Total Runs',runs)

#  total sixes,
with col3:
    six=ipl_ball[ipl_ball.batsman_run==6].shape[0]
    st.metric('Total Sixes', six)


col1,col2,col3=st.columns(3)
#  total wickets,

with col1:
    wickets=ipl_ball.isWicketDelivery.sum()
    st.metric('Total Wickets',wickets)

# total teams,

with col2:
    team1 = ipl_match['Team1']
    team2 = ipl_match['Team2']
    teams=pd.concat([team1, team2]).nunique()
    st.metric('Total Teams Played', teams)
# total centuries
with col3:
    ipl_century = ipl_ball.groupby(['ID', 'batter'])['batsman_run'].sum().reset_index()
    century=ipl_century[ipl_century['batsman_run']>=100].shape[0]
    st.metric('Total Centuries', century)