import pandas as pd
import streamlit as st

st.set_page_config(page_title="Streaming Analytics", layout="wide")
st.title("🎧 Streaming Service Analytics")

@st.cache_data
def load_data():
    df = pd.read_csv("../data/events.csv", parse_dates=["timestamp"])
    df["date"] = df["timestamp"].dt.date
    return df

df = load_data()

# Filters
c1, c2, c3, c4 = st.columns(4)
with c1:
    platforms = ["All"] + sorted(df["platform"].unique().tolist())
    platform = st.selectbox("Platform", platforms)
with c2:
    ab = ["All"] + sorted(df["ab_group"].unique().tolist())
    ab_group = st.selectbox("A/B Group", ab)
with c3:
    kids = ["All", "Kids only", "Non-kids"]
    kids_filter = st.selectbox("Kids Section", kids)
with c4:
    genres = ["All"] + sorted(df["genre"].unique().tolist())
    genre = st.selectbox("Genre", genres)

f = df.copy()
if platform != "All":
    f = f[f["platform"] == platform]
if ab_group != "All":
    f = f[f["ab_group"] == ab_group]
if kids_filter == "Kids only":
    f = f[f["is_kids"] == True]
elif kids_filter == "Non-kids":
    f = f[f["is_kids"] == False]
if genre != "All":
    f = f[f["genre"] == genre]

# DAU
st.subheader("DAU")
dau = f.groupby("date")["user_id"].nunique()
st.line_chart(dau)

# Completion vs Skip
st.subheader("Completion vs Skip (daily)")
subset = f[f["event"].isin(["play_complete","skip"])]
if not subset.empty:
    daily = subset.pivot_table(index="date", columns="event", values="user_id", aggfunc="nunique").fillna(0)
    daily["completion_rate"] = daily["play_complete"] / (daily["play_complete"] + daily["skip"]).replace({0:None})
    st.line_chart(daily[["play_complete","skip"]])
    st.line_chart(daily[["completion_rate"]])
else:
    st.info("No data for completion/skip in current filter.")

# Top genres/artists
st.subheader("Top Genres / Artists")
colA, colB = st.columns(2)
with colA:
    top_genres = f.groupby("genre")["user_id"].nunique().sort_values(ascending=False).head(10)
    st.bar_chart(top_genres)
with colB:
    top_artists = f.groupby("artist_id")["user_id"].nunique().sort_values(ascending=False).head(10)
    st.bar_chart(top_artists)

# A/B summary
st.subheader("A/B Test — Completion Rate by Group")
starts = f[f["event"]=="play_start"].groupby("user_id").size().rename("starts")
completes = f[f["event"]=="play_complete"].groupby("user_id").size().rename("completes")
ab_map = f.groupby("user_id")["ab_group"].agg(lambda x: x.mode()[0])
ab_df = pd.concat([starts, completes, ab_map], axis=1).fillna(0)
ab_df["completion_rate"] = ab_df["completes"] / ab_df["starts"].replace({0:None})
st.dataframe(ab_df.groupby("ab_group")["completion_rate"].mean().to_frame("mean_completion_rate"))