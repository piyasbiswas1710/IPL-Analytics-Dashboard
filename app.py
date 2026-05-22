import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

st.write('IPL dashboards')

ipl_match=pd.read_csv('IPL_Matches_2008_2022 (1).csv')
ipl_ball=pd.read_csv('IPL_Ball_by_Ball_2008_2022.csv')
ipl_merge=ipl_ball.merge(ipl_match,on='ID')
ipl_merge["IsBowlerWicket"] = ipl_merge["kind"].apply(lambda x: 1 if x in ["caught", 'caught and bowled', 'bowled', 'stumped','lbw', 'hit wicket'] else 0)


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
    wickets=ipl_merge.IsBowlerWicket.sum()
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



# Day objective graphical representation :
# runs per season

st.title('Runs Per Season ')
runs_season = ipl_merge.groupby("Season")["total_run"].sum()


fig, ax = plt.subplots()


runs_season.plot(kind="bar", color="blue", ax=ax)
ax.plot(runs_season.index, runs_season.values, color="black", marker="o")


ax.grid(True)
ax.set_xlabel("Season")
ax.set_ylabel("Total Runs")
ax.set_title("Season wise total runs")
# ax.set_xticklabels(runs_season.index, rotation="horizontal")

st.pyplot(fig)



# wickets per season
st.title('Wickets Per Season ')
wickets_season=ipl_merge.groupby('Season')['IsBowlerWicket'].sum()
fig1, ax1 = plt.subplots()


wickets_season.plot(kind="bar", color="red", ax=ax1)
ax1.plot(wickets_season.index, wickets_season.values, color="black", marker="^")


ax1.grid(True)
ax1.set_xlabel("Season")
ax1.set_ylabel("Total Wickets")
ax1.set_title("Season wise total wickets")
# ax.set_xticklabels(runs_season.index, rotation="horizontal")

st.pyplot(fig1)



# matches per season
st.title('Matches Per Season ')
matches_total = ipl_match.groupby('Season')['ID'].nunique()

fig2, ax2 = plt.subplots()

ax2.plot(
    matches_total.index,
    matches_total.values,
    color="black",
    marker="^"
)

ax2.grid(True)
ax2.set_xlabel("Season")
ax2.set_ylabel("Total Matches")
ax2.set_title("Total Matches per Season")
ax2.set_xticklabels(matches_total.index, rotation="vertical")
st.pyplot(fig2)

# toss winner vs match winner insights

st.title('Toss winner Vs Match winner insights')
# Is winning toss equates to match win
toss=round((ipl_match[ipl_match['TossWinner'] == ipl_match['WinningTeam']].shape[0]/ipl_match.shape[0])*100)
st.write(f'Teams winning toss won {toss}% of IPL matches.')
# Preferences after winning toss
bat=ipl_match[ipl_match['TossDecision']=='bat'].shape[0]
field=ipl_match[ipl_match['TossDecision']=='field'].shape[0]

labels = ["Batting", "Bowling"]
values = [bat, field]


fig3, ax3 = plt.subplots()

ax3.pie(
    values,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90,
    colors=["#1f77b4", "#ff7f0e"],
)

ax3.axis("equal")
ax3.set_title("Preferences after winning toss")

st.pyplot(fig3)
# average first innings score per season
st.title('Average first innings score per season')
run=ipl_merge[ipl_merge.innings==1].groupby('Season')['total_run'].sum().reset_index()
matches=ipl_match.groupby('Season')['ID'].nunique().reset_index()
first_innings=run.merge(matches,on='Season')
first_innings['average']=first_innings['total_run']/first_innings['ID']

fig4, ax4 = plt.subplots()


# first_innings.plot(kind="bar", color="green", ax=ax4)
ax4.plot(first_innings['Season'], first_innings['average'], color="black", marker="o")


ax4.grid(True)
ax4.set_xlabel("Season")
ax4.set_ylabel("Average Runs")
ax4.set_title("Average first innings score per season")
ax4.set_xticklabels(runs_season.index, rotation="vertical")

st.pyplot(fig4)