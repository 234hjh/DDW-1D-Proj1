import streamlit as st
from library import new_sorting_algorithm  # Importing your unchanged custom algorithm

st.set_page_config(page_title="Customer Menu", page_icon="🍱", layout="centered")

st.title("🍱 Customer Order Menu")
st.caption("Browse what we have fresh and available for today!")
st.markdown("---")

if 'bento_list' not in st.session_state:
    st.session_state['bento_list'] = []

def sort_data(key):
    # This fires up your custom quicksort script perfectly
    st.session_state['bento_list'] = new_sorting_algorithm(st.session_state['bento_list'], key)

if st.session_state['bento_list']:
    st.write("How would you like to view our options? Click a sorting rule:")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔤 Sort Alphabetically (A-Z)", use_container_width=True):
            sort_data("name")
            st.rerun()
    with col2:
        if st.button("🔥 Sort by Lowest Calories First", use_container_width=True):
            sort_data("calories")
            st.rerun()
            
    st.markdown("<br>", unsafe_allow_html=True)
    st.dataframe(st.session_state['bento_list'], use_container_width=True, hide_index=True)
else:
    st.warning("🏮 We are currently preparing our fresh batches! Please check back shortly.")