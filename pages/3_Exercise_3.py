import streamlit as st

st.set_page_config(page_title="Vendor Dashboard", page_icon="👨‍🍳", layout="centered")

st.title("👨‍🍳 Vendor Management Portal")
st.caption("Key in the bentos available for the day and manage your menu inventory.")
st.markdown("---")

# Access the shared menu state
if 'bento_list' not in st.session_state:
    st.session_state['bento_list'] = []

# Input Container
with st.container(border=True):
    st.subheader("📝 Update Daily Specials")
    input_str = st.text_input(
        "Enter Bento items available for the day:", 
        placeholder="e.g., Unagi Bento:650, Beef Yakiniku:700, Tofu Bento:450"
    )
    
    if st.button("✨ Set Daily Active Menu", type="primary", use_container_width=True):
        if input_str:
            try:
                items = input_str.split(',')
                new_data = []
                for item in items:
                    name, cal = item.split(':')
                    new_data.append({"name": name.strip(), "calories": int(cal.strip())})
                st.session_state['bento_list'] = new_data
                st.success("✅ Daily menu updated successfully!")
            except ValueError:
                st.error("⚠️ Format error! Please use layout -> Name:Calories, Name:Calories")

st.subheader("📊 Live Menu Overview")
if st.session_state['bento_list']:
    st.dataframe(st.session_state['bento_list'], use_container_width=True, hide_index=True)
    if st.button("🗑️ Wipe All Items", use_container_width=True):
        st.session_state['bento_list'] = []
        st.rerun()
else:
    st.info("💡 No items are currently active on the menu.")