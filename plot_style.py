"""Dark, fixed Cartesian plots for touch screens."""
import streamlit as st
from view3d import integer_axes

BG = "#111923"
TEXT = "#EEF4FA"
BLUE = "#79CBFF"
MINT = "#65E6C6"
GOLD = "#FFBF69"
GRID = "#344657"


def fixed_chart(fig, key):
    integer_axes(fig)
    fig.update_layout(
        template="plotly_dark", dragmode=False, paper_bgcolor=BG, plot_bgcolor=BG,
        font=dict(color=TEXT, size=14), colorway=[BLUE, GOLD, MINT, "#DEACFF"],
        legend=dict(orientation="h",y=-.22), margin=dict(l=8,r=12),
        hoverlabel=dict(bgcolor=BG,font_color=TEXT),
    )
    for update in (fig.update_xaxes, fig.update_yaxes):
        update(autorange=False, fixedrange=True, automargin=True,
               gridcolor=GRID, zerolinecolor="#A5B9C9", tickfont_size=14)
    st.plotly_chart(fig, width="stretch", theme=None, key=key,
                    config={"displayModeBar":False,"scrollZoom":False,"doubleClick":False,"responsive":True})
