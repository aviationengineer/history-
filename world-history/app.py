import os
import pandas as pd
import streamlit as st

BASE = os.path.dirname(os.path.abspath(__file__))

import io, urllib.request
from PIL import Image as PILImage
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CHART_URL = "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/71/Adams_Synchronological_Chart%2C_1881.jpg/3840px-Adams_Synchronological_Chart%2C_1881.jpg"
NAVY="#14213D"; GOLD="#C99700"; TEAL="#0E7C7B"; RUST="#B5541E"; CREAM="#FFF8E7"
plt.rcParams.update({"font.family":"DejaVu Sans","text.color":NAVY})

@st.cache_data(show_spinner="Loading the public-domain chart scan…")
def chart_image(part="full"):
    local = os.path.join(BASE, "assets", {"full":"chart_full.jpg","beginning":"chart_beginning.jpg",
                                          "middle":"chart_middle.jpg","end":"chart_end.jpg"}[part])
    if os.path.exists(local):
        return PILImage.open(local)
    data = urllib.request.urlopen(CHART_URL, timeout=30).read()
    im = PILImage.open(io.BytesIO(data)).convert("RGB"); W,H = im.size
    spans = {"full":(0,1),"beginning":(0,.27),"middle":(.36,.63),"end":(.72,1)}
    a,b = spans[part]
    return im.crop((int(W*a),0,int(W*b),H))

def lineage_fig():
    lineage=[("Adam",-4004,930),("Seth",-3874,912),("Enos",-3769,905),("Cainan",-3679,910),
    ("Mahalaleel",-3609,895),("Jared",-3544,962),("Enoch",-3382,365),("Methuselah",-3317,969),
    ("Lamech",-3130,777),("Noah",-2948,950),("Shem",-2446,600),("Heber",-2281,464),
    ("Abraham",-1996,175),("Isaac",-1896,180),("Jacob",-1836,147),("Moses",-1571,120),
    ("David",-1040,70),("Jesus (birth c. 6-4 BC)",-5,33)]
    fig,ax=plt.subplots(figsize=(14,8)); fig.patch.set_facecolor(CREAM); ax.set_facecolor(CREAM)
    for i,(name,start,life) in enumerate(lineage):
        c=GOLD if i<10 else TEAL if i<15 else RUST
        ax.barh(i,life,left=start,height=.62,color=c,edgecolor=NAVY,linewidth=.7)
        ax.text(start+life+35,i,f"{life} yrs",va="center",fontsize=9,fontweight="bold")
    ax.set_yticks(range(len(lineage))); ax.set_yticklabels([x[0] for x in lineage],fontsize=10)
    ax.invert_yaxis(); ax.set_xlim(-4100,250)
    ax.set_xlabel("Year (traditional biblical chronology - BC shown negative)")
    ax.set_title("The Lineage Stream: Adam to Noah to Abraham to David to Jesus\nLifespans as printed on Adams' chart / Genesis tradition",fontsize=14,fontweight="bold")
    ax.axvline(-2348,color=RUST,ls="--",lw=2); ax.text(-2348,-1.1,"Deluge\n2348 BC",color=RUST,ha="center",fontsize=9,fontweight="bold")
    ax.grid(axis="x",alpha=.25)
    for sp in ["top","right","left"]: ax.spines[sp].set_visible(False)
    fig.tight_layout(); return fig

def cleopatra_fig():
    fig,ax=plt.subplots(figsize=(14,4.2)); fig.patch.set_facecolor(CREAM); ax.set_facecolor(CREAM)
    ax.barh(1,39,left=-69,height=.45,color=GOLD,edgecolor=NAVY)
    ax.barh(0,38,left=-5,height=.45,color=TEAL,edgecolor=NAVY)
    ax.set_yticks([0,1]); ax.set_yticklabels(["Jesus\nc. 6-4 BC - c. AD 30/33","Cleopatra VII\n69-30 BC"],fontsize=11,fontweight="bold")
    ax.annotate("",xy=(-5,.5),xytext=(-30,.5),arrowprops=dict(arrowstyle="<->",color=RUST,lw=2))
    ax.text(-17.5,.62,"approx. 24-26 year gap",ha="center",color=RUST,fontweight="bold",fontsize=11,
            bbox=dict(boxstyle="round,pad=.35",fc="white",ec=RUST))
    ax.set_xlim(-80,48); ax.set_xlabel("Year BC  <-        ->  AD")
    ax.set_title("Was Cleopatra alive when Jesus was born?  No.",fontsize=16,fontweight="bold")
    ax.grid(axis="x",alpha=.25)
    for sp in ["top","right","left"]: ax.spines[sp].set_visible(False)
    fig.tight_layout(); return fig

def synchronisms_fig():
    rows=[("Great Sphinx built (c. 2550 BC)","Isaac / Jacob era on chart"),
    ("Trojan War (trad. c. 1184 BC)","Samuel / early Israelite kings era"),
    ("David & Goliath (c. 1020 BC)","then Homer's Iliad (c. 8th c. BC)"),
    ("Han Dynasty China (from 206 BC)","Roman Republic, Caesar, Christ"),
    ("Julius Caesar assassinated 44 BC","Cleopatra dies 30 BC"),
    ("Vesuvius / Pompeii AD 79","Colosseum opens AD 80")]
    fig,ax=plt.subplots(figsize=(14,5.4)); fig.patch.set_facecolor(CREAM); ax.set_facecolor(CREAM); ax.axis("off")
    ax.set_title("Synchronisms - same vertical line, different worlds",fontsize=15,fontweight="bold",pad=18)
    for i,(l,r) in enumerate(rows):
        y=1-(i+1)/(len(rows)+.4)
        ax.text(.02,y,l,transform=ax.transAxes,fontsize=11.5,fontweight="bold",va="center",
                bbox=dict(boxstyle="round,pad=.45",fc="#EAF2F2",ec=TEAL))
        ax.annotate("",xy=(.52,y),xytext=(.48,y),xycoords=ax.transAxes,arrowprops=dict(arrowstyle="<->",color=GOLD,lw=2.5))
        ax.text(.98,y,r,transform=ax.transAxes,fontsize=11.5,va="center",ha="right",
                bbox=dict(boxstyle="round,pad=.45",fc="#FFF1D6",ec=GOLD))
    fig.tight_layout(); return fig

st.set_page_config(page_title="Adam's Map of History", page_icon="📜", layout="wide")
st.markdown("""<style>
.stApp{background:#FFF8E7;color:#14213D}
h1,h2,h3{color:#14213D}
.card{background:#FFFFFF;border:2px solid #C99700;border-radius:14px;padding:16px;margin:8px 0;color:#14213D}
.small{color:#3D4A66;font-size:.92rem}
</style>""", unsafe_allow_html=True)

st.title("📜 Adam's Map of History — 6,000 Years on One Chart")
st.caption("Sebastian Cabot Adams' Synchronological Chart (1871) · ~23 feet long · 4004 BC to the 19th century")
st.warning("Framing: this is a 19th-century biblical-chronology chart. Dates and lifespans are presented as the chart's traditional biblical chronology, clearly labelled — not as verified scientific history.")

events = pd.read_csv(os.path.join(BASE, "data", "events.csv"))

def fmt(y):
    return f"{abs(int(y))} BC" if y < 0 else f"AD {int(y)}"

tab1, tab2, tab3, tab4 = st.tabs(["🕰️ Timeline Explorer", "🌳 Lineage", "🔀 Synchronisms", "👑 Cleopatra vs Jesus"])

with tab1:
    st.image(chart_image("full"),
             caption="Adams Synchronological Chart, 1881 edition (public domain). Scan: David Rumsey Map Collection via Wikimedia Commons.")
    c1, c2, c3 = st.columns(3)
    year = c1.slider("Travel to year", -4004, 1900, -30, step=1)
    window = c2.slider("Show events within ± years", 25, 1000, 250, step=25)
    regions = c3.multiselect("Region filter", sorted(events.region.unique()), default=sorted(events.region.unique()))
    eras = st.multiselect("Era filter", sorted(events.era.unique()), default=sorted(events.era.unique()))
    st.subheader(f"You are standing at {fmt(year)}")
    near = events[(events.year.between(year - window, year + window)) &
                  (events.region.isin(regions)) & (events.era.isin(eras))].sort_values("year")
    st.metric("Events in view", len(near))
    if near.empty:
        st.info("No chart events in this window — widen the ± years slider.")
    for _, r in near.iterrows():
        st.markdown(f"<div class='card'><b>{fmt(r.year)} — {r.event}</b><br>"
                    f"<span class='small'>{r.region} · {r.era} · Basis: {r.basis}</span><br>{r.note}</div>",
                    unsafe_allow_html=True)
    with st.expander("All events table"):
        st.dataframe(events.assign(Year=events.year.apply(fmt)).drop(columns=["year"]),
                     width='stretch', hide_index=True)

with tab2:
    st.header("The Lineage Stream: Adam → Noah → Abraham → David → Jesus")
    st.pyplot(lineage_fig())
    st.caption("Original diagram. Lifespans as printed on Adams' chart / Genesis tradition.")
    lineage = [("Adam",930),("Seth",912),("Enos",905),("Cainan",910),("Mahalaleel",895),
               ("Jared",962),("Enoch",365),("Methuselah",969),("Lamech",777),("Noah",950),
               ("Shem",600),("Heber",464),("Abraham",175),("Isaac",180),("Jacob",147),
               ("Moses",120),("David",70)]
    df = pd.DataFrame(lineage, columns=["Person", "Lifespan (yrs, as printed)"])
    st.dataframe(df, width='stretch', hide_index=True)
    st.markdown("**How to read it:** each coloured stream on the chart is a life. Because the early lifespans overlap so heavily, "
                "Adam's stream runs alongside descendants many generations down — that overlap is the chart's most striking visual claim. "
                "After the Deluge (2348 BC on the chart) the streams branch: Shem, Ham and Japheth lines spread into the nations — "
                "China, Babylon, Egypt and beyond — while the central lineage continues through Heber, Abraham, Isaac and Jacob.")
    st.image(chart_image("beginning"),
             caption="Detail: the chart's opening panels — Adam, Seth, Enos and the patriarch streams (public domain).")

with tab3:
    st.header("Synchronisms: same vertical line, different worlds")
    st.pyplot(synchronisms_fig())
    st.caption("Original diagram of the chart's famous juxtapositions.")
    cards = [
        ("Great Sphinx ↔ Isaac / Jacob", "The chart places Egypt's Sphinx in the era of Isaac and Jacob. Modern Egyptology dates the Sphinx to c. 2550 BC, earlier than the chart's patriarch dates — a good example of where 1871 chronology and modern dating differ."),
        ("Trojan War ↔ Samuel", "Traditional Trojan War date c. 1184 BC falls, on the chart, around Samuel and the first Israelite kings."),
        ("David & Goliath → Homer", "David (c. 1040–970 BC) comes first; Homer's Iliad (c. 8th century BC) is composed centuries later, though it sings of the earlier Trojan War."),
        ("Han China ↔ Caesar ↔ Christ", "China's Han Dynasty (206 BC–AD 220) spans Julius Caesar, Cleopatra and the birth of Jesus — three worlds, one vertical line."),
        ("Vesuvius ↔ Colosseum", "Pompeii is buried in AD 79; Rome's Colosseum opens the next year, AD 80."),
    ]
    for title, body in cards:
        st.markdown(f"<div class='card'><b>{title}</b><br>{body}</div>", unsafe_allow_html=True)
    st.image(chart_image("middle"),
             caption="Detail: middle panels — nations, empires and cultures branching (public domain).")

with tab4:
    st.header("Was Cleopatra alive when Jesus was born?")
    st.success("No. Cleopatra VII died in 30 BC. Jesus was born c. 6–4 BC — about 24–26 years later (the video rounds this to ~30 years).")
    st.pyplot(cleopatra_fig())
    st.caption("Original timeline diagram.")
    st.markdown("Cleopatra reigned 51–30 BC and died after Octavian's victory at Actium. Her death ended Ptolemaic Egypt; "
                "by the time of Jesus' birth, Egypt and Judea were both under Roman power — which is why the chart shows the Roman stream "
                "running across both stories.")
    st.image(chart_image("end"),
             caption="Detail: final panels — to the early US presidents (public domain).")

st.divider()
st.caption("Sources: Adams Synchronological Chart (1871; 1881 edition scan, David Rumsey Map Collection via Wikimedia Commons, public domain) · "
           "Smithsonian National Museum of American History · Wikipedia summary of the chart. Original diagrams created for this app. "
           "Traditional dates labelled as chart claims; modern approximate dates labelled as such.")
