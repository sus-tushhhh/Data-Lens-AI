import streamlit as st

# -----------------------------------------Page Config--------------------------------------------
st.set_page_config(page_title=f"{st.session_state.page} | Data Lens AI", 
                   page_icon=st.session_state.icon_dict.get(st.session_state.page), 
                   initial_sidebar_state="expanded", 
                   layout='wide')
st.title(f"Data Lens AI &nbsp;|&nbsp; :rainbow[{st.session_state.page}]", text_alignment='center')
st.subheader(st.session_state.file)
st.write(st.session_state.df.name)


with st.sidebar:
    with st.container(border=True):
        st.subheader(":blue[Page Selection : ]")

        if st.button("Home", type='secondary', width="stretch"):
            st.switch_page("home.py")

        if st.button("Data Analytics", type='secondary', width="stretch"):
            st.switch_page("pages/data_analytics.py")

        if st.button("Data Visualization", type='primary', width="stretch"):
            pass

        if st.button("AI Assistant", type='secondary', width="stretch"):
            st.switch_page("pages/ai_assistant.py")