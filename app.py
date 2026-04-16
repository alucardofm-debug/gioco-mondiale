import streamlit as st
import random

# CONFIG PAGINA
st.set_page_config(page_title="Global Commander", layout="wide")

# STILE (tipo Football Manager)
st.markdown("""
<style>
body {
    background-color: #0f172a;
}
.main {
    background-color: #0f172a;
}
.block-container {
    padding-top: 2rem;
}
.fm-header {
    background: #020617;
    padding: 20px;
    border-radius: 10px;
    border: 1px solid #334155;
    margin-bottom: 20px;
}
.fm-title {
    font-size: 32px;
    font-weight: bold;
    color: #deff9a;
}
.fm-sub {
    color: #94a3b8;
    font-size: 14px;
}
.fm-card {
    background: #1e293b;
    padding: 15px;
    border-radius: 8px;
    border: 1px solid #334155;
}
.fm-metric {
    font-size: 22px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# STATO
if "giorno" not in st.session_state:
    st.session_state.giorno = 1
    st.session_state.morale = 75
    st.session_state.coesione = 60

# HEADER
st.markdown(f"""
<div class="fm-header">
    <div class="fm-title">GLOBAL COMMANDER</div>
    <div class="fm-sub">Giorno {st.session_state.giorno} | CT: Fabrizio Massa</div>
</div>
""", unsafe_allow_html=True)

# DASHBOARD
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="fm-card">Morale Squadra<br><div class="fm-metric">'+str(st.session_state.morale)+'%</div></div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="fm-card">Coesione<br><div class="fm-metric">'+str(st.session_state.coesione)+'%</div></div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="fm-card">Forma Media<br><div class="fm-metric">'+str(random.randint(70,90))+'%</div></div>', unsafe_allow_html=True)

st.markdown("## 🎮 Centro di Controllo")

# AZIONI
if st.button("➡️ Avanza Giorno"):
    st.session_state.giorno += 1
    st.session_state.morale += random.randint(-2, 2)
    st.session_state.coesione += random.randint(-1, 2)
    st.rerun()

if st.button("⚽ Simula Partita"):
    gol_ita = random.randint(0,3)
    gol_avv = random.randint(0,3)

    st.markdown(f"""
    <div class="fm-card">
        <h2 style='color:#deff9a;'>ITALIA {gol_ita} - {gol_avv} AVVERSARIO</h2>
        <p style='color:#94a3b8;'>Partita simulata</p>
    </div>
    """, unsafe_allow_html=True)
