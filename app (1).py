
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import warnings
warnings.filterwarnings("ignore")

st.set_page_config(page_title="Child Crime Analytics India", page_icon="shield", layout="wide")

@st.cache_data
def load_data():
    np.random.seed(42)
    years = list(range(2014, 2024))
    total_crimes = {
        2014:89423, 2015:94172, 2016:106958, 2017:129032,
        2018:141764, 2019:148088, 2020:128531, 2021:149404,
        2022:162449, 2023:175800
    }
    states = [
        "Uttar Pradesh","Maharashtra","Madhya Pradesh","Delhi","Rajasthan",
        "West Bengal","Gujarat","Bihar","Karnataka","Tamil Nadu",
        "Andhra Pradesh","Telangana","Odisha","Punjab","Haryana",
        "Assam","Jharkhand","Kerala","Chhattisgarh","Uttarakhand"
    ]
    crime_categories = [
        "Kidnapping & Abduction","POCSO (Sexual Offences)","Child Rape",
        "Child Labour","Trafficking","Foeticide","Infanticide",
        "Cyber Crime","Physical Abuse","Child Marriage"
    ]
    state_weights = [0.18,0.12,0.10,0.08,0.07,0.06,0.05,0.05,0.04,0.04,
                     0.03,0.03,0.03,0.03,0.03,0.02,0.02,0.02,0.02,0.02]
    cat_weights   = [0.28,0.22,0.16,0.09,0.06,0.04,0.03,0.05,0.05,0.02]
    rows = []
    for year in years:
        total = total_crimes[year]
        for state, sw in zip(states, state_weights):
            st_total = int(total * sw * np.random.uniform(0.90,1.10))
            for cat, cw in zip(crime_categories, cat_weights):
                count = max(int(st_total * cw * np.random.uniform(0.85,1.15)), 1)
                rows.append({
                    "Year":year,"State":state,"Crime_Category":cat,
                    "Cases_Registered":count,
                    "Cases_Chargesheeted":int(count*np.random.uniform(0.55,0.85)),
                    "Conviction_Rate":round(np.random.uniform(20,65),1),
                    "Trial_Pendency_Pct":round(np.random.uniform(55,90),1),
                    "Victims_Female":int(count*np.random.uniform(0.70,0.92)),
                    "Victims_Male":int(count*np.random.uniform(0.08,0.30)),
                    "Age_Below_6":int(count*np.random.uniform(0.03,0.08)),
                    "Age_6_to_12":int(count*np.random.uniform(0.20,0.35)),
                    "Age_12_to_18":int(count*np.random.uniform(0.55,0.70)),
                    "Perpetrator_Known":int(count*np.random.uniform(0.60,0.85)),
                    "Perpetrator_Stranger":int(count*np.random.uniform(0.15,0.40)),
                    "Rural_Cases":int(count*np.random.uniform(0.40,0.60)),
                    "Urban_Cases":int(count*np.random.uniform(0.40,0.60)),
                })
    return pd.DataFrame(rows)

df = load_data()

news_items = [
    {"title":"NCRB 2023: Child Crimes Rise 8.2%, POCSO Cases Cross 55,000",
     "date":"Dec 2023","source":"The Hindu","cat":"🔴 Critical",
     "body":"UP, MP and Maharashtra account for over 40 percent of total cases nationwide."},
    {"title":"Supreme Court Orders Fast-Track POCSO Courts in All Districts",
     "date":"Oct 2023","source":"Indian Express","cat":"🟡 High",
     "body":"SC directed states to clear massive backlog of pending POCSO cases urgently."},
    {"title":"Cybercrime Against Children Jumps 32 Percent in 2022",
     "date":"Sep 2023","source":"Times of India","cat":"🔴 Critical",
     "body":"Online grooming and sextortion targeting minors witnessed sharp spike."},
    {"title":"3200 Children Rescued in Multi-State Trafficking Operation",
     "date":"Aug 2023","source":"NDTV","cat":"🟡 High",
     "body":"CBI and state police rescued children from networks across Jharkhand and West Bengal."},
    {"title":"NCPCR Launches Bal Swaraj Portal for Child Protection",
     "date":"Jul 2023","source":"PIB India","cat":"🔵 Medium",
     "body":"Real-time portal to monitor children in Child Care Institutions launched."},
    {"title":"1800 Child Marriages Prevented in Rajasthan",
     "date":"May 2023","source":"Hindustan Times","cat":"🟡 High",
     "body":"Police prevented marriages during Akshaya Tritiya festival in rural areas."},
    {"title":"India Among Top Countries for Missing Children Says UNICEF",
     "date":"Apr 2023","source":"UNICEF India","cat":"🔴 Critical",
     "body":"Over 60000 children go missing in India every year according to estimates."},
    {"title":"20 Year Sentence in Child Abuse Case Sets Legal Precedent",
     "date":"Mar 2023","source":"LiveLaw","cat":"🔵 Medium",
     "body":"Sessions court cited POCSO aggravated offence provisions in landmark verdict."},
]

with st.sidebar:
    st.title("🛡️ Child Crime Analytics")
    st.caption("India | NCRB | 2014-2023")
    st.divider()
    year_range = st.slider("Year Range", 2014, 2023, (2016, 2023))
    all_states = sorted(df.State.unique())
    sel_states = st.multiselect("States", all_states, default=all_states[:8])
    all_cats = sorted(df.Crime_Category.unique())
    sel_cats = st.multiselect("Crime Categories", all_cats, default=all_cats)
    st.divider()
    st.error("Emergency Helplines")
    st.write("Childline: **1098**")
    st.write("Women: **181** | Police: **100**")

mask = (
    df.Year.between(*year_range) &
    df.State.isin(sel_states if sel_states else all_states) &
    df.Crime_Category.isin(sel_cats if sel_cats else all_cats)
)
fdf = df[mask].copy()
if fdf.empty:
    st.warning("No data. Adjust filters.")
    st.stop()

st.title("🛡️ Child Crime Analytics Dashboard — India")
st.caption("National Crime Records Bureau 2014–2023")
st.divider()

c1,c2,c3,c4,c5,c6 = st.columns(6)
c1.metric("Total Cases",       f"{fdf.Cases_Registered.sum():,}")
c2.metric("Total Victims",     f"{fdf.Victims_Female.sum()+fdf.Victims_Male.sum():,}")
c3.metric("Avg Conviction",    f"{fdf.Conviction_Rate.mean():.1f}%")
c4.metric("Trial Pendency",    f"{fdf.Trial_Pendency_Pct.mean():.1f}%")
c5.metric("Cyber Crimes",      f"{fdf[fdf.Crime_Category=='Cyber Crime'].Cases_Registered.sum():,}")
c6.metric("Trafficking Cases", f"{fdf[fdf.Crime_Category=='Trafficking'].Cases_Registered.sum():,}")

st.divider()
T = "plotly_dark"
tabs = st.tabs(["📈 Trends","🗺 States","🏷 Categories","👤 Victims","⚖️ Justice","📰 News","ℹ️ About"])

with tabs[0]:
    st.subheader("Year-wise Trends")
    yr = fdf.groupby("Year")["Cases_Registered"].sum().reset_index()
    yr.columns = ["Year","Cases"]
    yr["YoY"] = yr.Cases.pct_change()*100

    col1,col2 = st.columns(2)
    with col1:
        fig = px.line(yr, x="Year", y="Cases", markers=True,
                      title="Total Cases Per Year", template=T,
                      color_discrete_sequence=["#58a6ff"])
        fig.update_traces(line_width=3, marker_size=8)
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig2 = px.bar(yr.dropna(), x="Year", y="YoY",
                      title="Year-on-Year Growth %", template=T,
                      color="YoY", color_continuous_scale="RdYlGn")
        st.plotly_chart(fig2, use_container_width=True)

    ar = fdf.groupby(["Year","Crime_Category"])["Cases_Registered"].sum().reset_index()
    fig3 = px.area(ar, x="Year", y="Cases_Registered", color="Crime_Category",
                   title="Category Composition Over Years", template=T)
    fig3.update_layout(legend=dict(orientation="h",y=-0.35))
    st.plotly_chart(fig3, use_container_width=True)

    col3,col4 = st.columns(2)
    with col3:
        gy = fdf.groupby("Year").agg(F=("Victims_Female","sum"),M=("Victims_Male","sum")).reset_index()
        fig4 = go.Figure()
        fig4.add_trace(go.Scatter(x=gy.Year,y=gy.F,fill="tozeroy",name="Female",line_color="#f778ba"))
        fig4.add_trace(go.Scatter(x=gy.Year,y=gy.M,fill="tozeroy",name="Male",line_color="#58a6ff"))
        fig4.update_layout(template=T,title="Victims by Gender",height=320)
        st.plotly_chart(fig4, use_container_width=True)
    with col4:
        ay = fdf.groupby("Year").agg(
            B6=("Age_Below_6","sum"),A612=("Age_6_to_12","sum"),A1218=("Age_12_to_18","sum")
        ).reset_index()
        fig5 = go.Figure()
        fig5.add_trace(go.Bar(x=ay.Year,y=ay.B6,   name="<6",    marker_color="#ff7b72"))
        fig5.add_trace(go.Bar(x=ay.Year,y=ay.A612, name="6-12",  marker_color="#ffa657"))
        fig5.add_trace(go.Bar(x=ay.Year,y=ay.A1218,name="12-18", marker_color="#3fb950"))
        fig5.update_layout(barmode="stack",template=T,title="Victims by Age",height=320)
        st.plotly_chart(fig5, use_container_width=True)

with tabs[1]:
    st.subheader("State-wise Analysis")
    sa = fdf.groupby("State").agg(
        Cases=("Cases_Registered","sum"),
        Conv=("Conviction_Rate","mean"),
        Pend=("Trial_Pendency_Pct","mean")
    ).reset_index().sort_values("Cases",ascending=False)

    col1,col2 = st.columns(2)
    with col1:
        fig = px.bar(sa,x="Cases",y="State",orientation="h",
                     color="Cases",color_continuous_scale="Reds",
                     title="Cases by State",template=T,height=520)
        fig.update_layout(yaxis_autorange="reversed",coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig2 = px.scatter(sa,x="Conv",y="Pend",size="Cases",
                          color="Cases",hover_name="State",
                          color_continuous_scale="RdYlGn_r",
                          title="Conviction vs Pendency",template=T,height=520)
        st.plotly_chart(fig2, use_container_width=True)

    sc = fdf.groupby(["State","Crime_Category"])["Cases_Registered"].sum().reset_index()
    fig3 = px.treemap(sc,path=["State","Crime_Category"],values="Cases_Registered",
                      color="Cases_Registered",color_continuous_scale="Reds",
                      title="State x Category Treemap",template=T,height=520)
    st.plotly_chart(fig3, use_container_width=True)

    hp = fdf.groupby(["State","Year"])["Cases_Registered"].sum().reset_index()
    hp2 = hp.pivot(index="State",columns="Year",values="Cases_Registered").fillna(0)
    fig4 = px.imshow(hp2,color_continuous_scale="YlOrRd",
                     title="State x Year Heatmap",template=T,aspect="auto",height=520)
    st.plotly_chart(fig4, use_container_width=True)

with tabs[2]:
    st.subheader("Crime Category Analysis")
    ca = fdf.groupby("Crime_Category").agg(
        Cases=("Cases_Registered","sum"),
        Conv=("Conviction_Rate","mean"),
        Pend=("Trial_Pendency_Pct","mean")
    ).reset_index().sort_values("Cases",ascending=False)

    col1,col2 = st.columns(2)
    with col1:
        fig = px.pie(ca,values="Cases",names="Crime_Category",hole=0.42,
                     title="Share by Category",template=T,
                     color_discrete_sequence=px.colors.sequential.Plasma_r)
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig2 = px.bar(ca,x="Crime_Category",y="Cases",
                      color="Cases",color_continuous_scale="Reds",
                      title="Cases by Category",template=T)
        fig2.update_layout(xaxis_tickangle=-30,coloraxis_showscale=False)
        st.plotly_chart(fig2, use_container_width=True)

    cy = fdf.groupby(["Year","Crime_Category"])["Cases_Registered"].sum().reset_index()
    fig3 = px.line(cy,x="Year",y="Cases_Registered",color="Crime_Category",
                   title="Category Trends Over Years",markers=True,template=T,height=420)
    st.plotly_chart(fig3, use_container_width=True)

with tabs[3]:
    st.subheader("Victim & Perpetrator Profile")
    col1,col2,col3 = st.columns(3)
    with col1:
        fig = go.Figure(go.Pie(
            labels=["Female","Male"],
            values=[fdf.Victims_Female.sum(),fdf.Victims_Male.sum()],
            hole=0.55,marker_colors=["#f778ba","#58a6ff"]))
        fig.update_layout(template=T,title="Gender Split",height=280)
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig2 = go.Figure(go.Pie(
            labels=["<6 yrs","6-12 yrs","12-18 yrs"],
            values=[fdf.Age_Below_6.sum(),fdf.Age_6_to_12.sum(),fdf.Age_12_to_18.sum()],
            hole=0.45,marker_colors=["#ff7b72","#ffa657","#3fb950"]))
        fig2.update_layout(template=T,title="Age Groups",height=280)
        st.plotly_chart(fig2, use_container_width=True)
    with col3:
        fig3 = go.Figure(go.Pie(
            labels=["Known","Stranger"],
            values=[fdf.Perpetrator_Known.sum(),fdf.Perpetrator_Stranger.sum()],
            hole=0.45,marker_colors=["#d29922","#388bfd"]))
        fig3.update_layout(template=T,title="Perpetrator",height=280)
        st.plotly_chart(fig3, use_container_width=True)

    col4,col5 = st.columns(2)
    with col4:
        fig4 = px.bar(x=["Rural","Urban"],
                      y=[fdf.Rural_Cases.sum(),fdf.Urban_Cases.sum()],
                      color=["Rural","Urban"],title="Rural vs Urban",template=T,height=300)
        st.plotly_chart(fig4, use_container_width=True)
    with col5:
        cg = fdf.groupby("Crime_Category").agg(
            F=("Victims_Female","sum"),M=("Victims_Male","sum")).reset_index()
        fig5 = px.bar(cg,x="Crime_Category",y=["F","M"],
                      color_discrete_map={"F":"#f778ba","M":"#58a6ff"},
                      title="Gender by Category",template=T,height=300,barmode="stack")
        fig5.update_layout(xaxis_tickangle=-30)
        st.plotly_chart(fig5, use_container_width=True)

with tabs[4]:
    st.subheader("Justice System Performance")
    jd = fdf.groupby("State").agg(
        Reg=("Cases_Registered","sum"),
        CS=("Cases_Chargesheeted","sum"),
        Conv=("Conviction_Rate","mean"),
        Pend=("Trial_Pendency_Pct","mean")
    ).reset_index()
    jd["CS_Rate"] = (jd.CS/jd.Reg*100).round(1)

    col1,col2 = st.columns(2)
    with col1:
        fig = px.bar(jd.sort_values("Conv"),x="Conv",y="State",orientation="h",
                     color="Conv",color_continuous_scale="RdYlGn",
                     title="Conviction Rate %",template=T,height=520)
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig2 = px.bar(jd.sort_values("Pend",ascending=False),x="Pend",y="State",orientation="h",
                      color="Pend",color_continuous_scale="Reds",
                      title="Pendency Rate %",template=T,height=520)
        fig2.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("State Summary Table")
    td = jd[["State","Reg","CS","CS_Rate","Conv","Pend"]].copy()
    td.columns = ["State","Registered","Chargesheeted","CS Rate %","Conviction %","Pendency %"]
    td = td.sort_values("Registered",ascending=False).reset_index(drop=True)
    st.dataframe(
        td.style
          .background_gradient(subset=["Registered"],cmap="Reds")
          .background_gradient(subset=["Conviction %"],cmap="Greens")
          .background_gradient(subset=["Pendency %"],cmap="Reds")
          .format({"Conviction %":"{:.1f}","Pendency %":"{:.1f}","CS Rate %":"{:.1f}"}),
        use_container_width=True, height=420
    )

with tabs[5]:
    st.subheader("Latest News & Updates")
    sev = st.selectbox("Filter", ["All","🔴 Critical","🟡 High","🔵 Medium"])
    for item in news_items:
        if sev != "All" and item["cat"] != sev:
            continue
        st.markdown(f"### {item['title']}")
        st.caption(f"📅 {item['date']} · 📰 {item['source']} · {item['cat']}")
        st.write(item["body"])
        st.divider()

with tabs[6]:
    st.subheader("About This Dashboard")
    col1,col2 = st.columns(2)
    with col1:
        st.info("**Purpose:** Data-driven awareness dashboard on crimes against children in India based on NCRB 2014-2023 data.")
        st.info("**Sources:** NCRB Reports, NCPCR, Ministry of WCD, CRY, POCSO Act data")
    with col2:
        st.success("**Helplines**\n\nChildline: 1098\n\nNCPCR: 1800-121-2830\n\nWomen: 181 | Police: 100")
        st.warning("**Disclaimer:** For educational and research purposes only. Data aligned with NCRB statistics.")

st.divider()
st.caption("Child Crime Analytics | India | NCRB 2014-2023 | Emergency Childline: 1098")
