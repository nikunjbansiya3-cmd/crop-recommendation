"""Visual styling and HTML components for the Streamlit app."""
from html import escape

import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;800&family=Noto+Sans+Devanagari:wght@400;600;800&family=Noto+Sans+Gujarati:wght@400;600;800&family=Noto+Sans+Kannada:wght@400;600;800&family=Noto+Sans+Tamil:wght@400;600;800&family=Noto+Sans+Telugu:wght@400;600;800&display=swap');
html, body, p, label, input, button, h1, h2, h3 {
  font-family: 'Noto Sans','Noto Sans Devanagari','Noto Sans Gujarati','Noto Sans Kannada',
               'Noto Sans Tamil','Noto Sans Telugu',sans-serif !important;
}
.block-container { max-width: 820px; padding-top: 3.5rem; }
h1 { font-weight: 800 !important; line-height: 1.3 !important; }
[data-testid="stMetric"] { border-left: 3px solid #1F6B45; padding-left: .75rem; }
[data-testid="stMetricValue"] { font-size: 1.35rem; }
[data-testid="stForm"] { background: #EDF3EC; border: 0; border-radius: 14px; }
.result { background: #1F6B45; color: #fff; border-radius: 16px; padding: 1.5rem; margin: 1rem 0; }
.result .crop { font-size: 2rem; font-weight: 800; line-height: 1.35; }
.result .facts { display: flex; flex-wrap: wrap; gap: .4rem 2rem; margin-top: .75rem; }
.rank { margin-bottom: .9rem; }
.rank div:first-child { display: flex; justify-content: space-between; gap: 1rem; }
.track { background: #DFE8DE; border-radius: 6px; height: 10px; margin-top: .3rem; }
.fill { background: #D99A0B; border-radius: 6px; height: 100%; }
@media (max-width: 640px) { h1 { font-size: 1.65rem !important; } h2, h3 { font-size: 1.25rem !important; } }

@import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@700;800&family=Baloo+Bhai+2:wght@700;800&family=Baloo+Tamma+2:wght@700;800&family=Baloo+Thambi+2:wght@700;800&family=Baloo+Tammudu+2:wght@700;800&display=swap');
.stApp { background: #E9F0E4; }
h1,h2,h3,.hero-title,.crop,.tile b { font-family:'Baloo 2','Baloo Bhai 2','Baloo Tamma 2','Baloo Thambi 2','Baloo Tammudu 2',sans-serif !important; }
.hero { position:relative; overflow:hidden; border-radius:28px; padding:2.2rem 2rem 7rem; color:#fff; background:linear-gradient(165deg,#0B3525,#1F6B45); }
.hero-title { font-size:clamp(2rem,6vw,3.3rem); font-weight:800; line-height:1.15; max-width:80%; }
.hero p { max-width:34rem; opacity:.9; }
.sun { position:absolute; right:2rem; top:2rem; width:4.5rem; height:4.5rem; border-radius:50%; background:#F5B82E; box-shadow:0 0 0 14px #f5b82e33; }
.field { position:absolute; left:-10%; right:-10%; bottom:-45px; height:120px; border-radius:50% 50% 0 0; background:repeating-linear-gradient(100deg,#8DBB45 0 22px,#5E9638 22px 44px); }
[data-testid="stVerticalBlockBorderWrapper"]:has(h3), [class*="st-key-card"] { background:#fff; border-radius:24px; box-shadow:0 8px 28px #17261d14; }
[class*="st-key-card"] { padding:1.4rem; border:0; }
.tiles { display:grid; grid-template-columns:repeat(auto-fit,minmax(130px,1fr)); gap:.75rem; margin:.5rem 0; }
.tile { border-radius:18px; padding:1rem; color:#17261D; }
.tile i { font-style:normal; font-size:1.6rem; } .tile b { display:block; font-size:1.5rem; line-height:1.4; } .tile small { opacity:.75; }
[data-testid="stTabs"] [role="tablist"] { gap:.5rem; }
.stButton button, [data-testid="stFormSubmitButton"] button { border-radius:999px; }
[data-testid="stFormSubmitButton"] button { min-height:3.2rem; box-shadow:0 8px 18px #1f6b4540; }
.result { position:relative; overflow:hidden; background:linear-gradient(135deg,#F7C548,#F29F3D); color:#1D2A14; border-radius:24px; padding:1.8rem; }
.result .emoji { position:absolute; right:1.2rem; top:.6rem; font-size:5rem; }
.result .crop { font-size:clamp(1.5rem,4vw,2rem); max-width:80%; }
@media (max-width:640px) { .hero { padding:1.5rem 1.25rem 6rem; } .sun { width:2.8rem; height:2.8rem; right:1.2rem; top:1.2rem; } .result .emoji { font-size:3rem; } }

.block-container { max-width:900px; }
.hero { padding-top:2.6rem; box-shadow:0 18px 40px #0b35253d; }
.hero-title { font-size:clamp(1.8rem,4.2vw,2.7rem); max-width:85%; }
[data-testid="stTabs"] [role="tablist"] { background:#fff; border-radius:999px; padding:.35rem; }
[data-testid="stTabs"] [role="tab"] { flex:1; justify-content:center; border-radius:999px; padding:0 1rem; }
[data-testid="stTabs"] [role="tab"][aria-selected="true"] { background:#1F6B45; }
[data-testid="stTabs"] [role="tab"][aria-selected="true"] p { color:#fff; }
[data-testid="stTabs"] [data-baseweb="tab-highlight"], [data-testid="stTabs"] [data-baseweb="tab-border"] { display:none; }
.podium { display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr)); gap:.75rem; }
.pod { background:#fff; border-radius:20px; padding:1.2rem; text-align:center; box-shadow:0 8px 22px #17261d14; }
.pod:first-child { outline:3px solid #F2B230; }
.pod .icon { font-size:2.8rem; } .pod b { display:block; margin:.2rem 0; }
</style>
"""


def inject_css() -> None:
    st.markdown(CSS, unsafe_allow_html=True)


def hero(title: str, subtitle: str) -> None:
    st.markdown(
        f'<div class="hero"><div class="sun"></div><div class="hero-title">{escape(title)}</div>'
        f'<p>{escape(subtitle)}</p><div class="field"></div></div>',
        unsafe_allow_html=True,
    )


def tiles(rows: list) -> None:
    colors = ["#FFE3C2", "#D5ECF7", "#DCE4FB", "#E4F1D4"]
    html = "".join(
        f'<div class="tile" style="background:{c}"><i>{icon}</i><b>{escape(value)}</b><small>{escape(label)}</small></div>'
        for (icon, label, value), c in zip(rows, colors)
    )
    st.markdown(f'<div class="tiles">{html}</div>', unsafe_allow_html=True)


EMOJI = dict(apple="🍎", banana="🍌", blackgram="🫘", chickpea="🫘", coconut="🥥", coffee="☕", cotton="☁️",
             grapes="🍇", jute="🌿", kidneybeans="🫘", lentil="🫘", maize="🌽", mango="🥭", mothbeans="🫘",
             mungbean="🫛", muskmelon="🍈", orange="🍊", papaya="🍈", pigeonpeas="🫛", pomegranate="🔴",
             rice="🌾", watermelon="🍉")


def result_card(title: str, confidence: str, facts: list, crop: str) -> None:
    items = "".join(f"<span>{escape(k)}: <b>{escape(v)}</b></span>" for k, v in facts)
    st.markdown(
        f'<div class="result"><div class="emoji">{EMOJI.get(crop, "🌱")}</div><div class="crop">{escape(title)}</div>'
        f'<div>{escape(confidence)}</div><div class="facts">{items}</div></div>',
        unsafe_allow_html=True,
    )


def ranking(rows: list) -> None:
    html = "".join(
        f'<div class="pod"><div class="icon">{EMOJI.get(key, "🌱")}</div><b>{escape(name)}</b>{pct:.1f}%'
        f'<div class="track"><div class="fill" style="width:{pct:.1f}%"></div></div></div>'
        for key, name, pct in rows
    )
    st.markdown(f'<div class="podium">{html}</div>', unsafe_allow_html=True)
