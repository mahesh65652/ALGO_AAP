from home_care import run_home_care
from ramavat_bazar import run_ramavat_bazar
import streamlit as st

st.set_page_config(
    page_title="RAMAVAT HOME CARE & BAZAR",
    page_icon="🧾",
    layout="centered",
    initial_sidebar_state="collapsed",
)

if "active_app" not in st.session_state:
  st.session_state.active_app = "HOME_CARE"

c1, c2 = st.columns(2)
with c1:
  if st.button(
      "🧾 RAMAVAT HOME CARE (No Login)",
      key="go_hc",
      use_container_width=True,
  ):
    st.session_state.active_app = "HOME_CARE"
    st.rerun()
with c2:
  if st.button(
      "🏛️ RAMAVAT_BAZAR (Login)",
      key="go_bz",
      use_container_width=True,
  ):
    st.session_state.active_app = "BAZAR"
    st.rerun()

if st.session_state.active_app == "HOME_CARE":
  run_home_care()
else:
  run_ramavat_bazar()
