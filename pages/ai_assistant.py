import streamlit as st
from dataclasses import dataclass

# -----------------------------------------Page Config--------------------------------------------
st.set_page_config(page_title=f"{st.session_state.page} | Data Lens AI", 
                   page_icon=st.session_state.icon_dict.get(st.session_state.page), 
                   initial_sidebar_state="expanded", 
                   layout='wide')
st.title(f"Data Lens AI &nbsp;|&nbsp; :rainbow[{st.session_state.page}]", text_alignment='center')


with st.sidebar:
    with st.container(border=True):
        st.subheader(":blue[Page Selection : ]")

        if st.button("Home", type='secondary', width="stretch"):
            st.switch_page("home.py")

        if st.button("Data Analytics", type='secondary', width="stretch"):
            st.switch_page("pages/data_analytics.py")

        if st.button("Data Visualization", type='secondary', width="stretch"):
            st.switch_page("pages/data_visualization.py")

        if st.button("AI Assistant", type='primary', width="stretch"):
            pass


# -----------------------------------------Main Content--------------------------------------------

@dataclass
class Chat:
    user_msg: str
    ai_msg: str

user_input = st.chat_input(placeholder="Ask a question")

def max_chat_area(type):
    if type == "user":
        return st.columns([3, 7])[1]
    else:
        return st.columns([7, 3])[0]


with st.container(height=580, autoscroll=True):
    if "chat_history" in st.session_state:
        for i in st.session_state.chat_history:
            with max_chat_area("user"):
                with st.container(horizontal=False, horizontal_alignment="right"):
                    with st.chat_message(name="user", avatar="👨‍💻", width="content"):
                        with st.container(border=True):
                            st.text(i.user_msg)

            with max_chat_area("ai"):
                with st.container(horizontal=False, horizontal_alignment="left"):
                    with st.chat_message(name="user", avatar="🧠", width="content"):
                        with st.container(border=True):
                            st.text(i.ai_msg)

    else:
        st.session_state.chat_history = []
    
    if user_input:
        with max_chat_area("user"):
            with st.container(horizontal=True, horizontal_alignment="right"):
                with st.chat_message(name="user", avatar="👨‍💻", width="content"):
                    with st.container(border=True):
                        st.text(user_input)

        with max_chat_area("ai"):
            with st.container(horizontal=True, horizontal_alignment="left"):
                with st.chat_message(name="user", avatar="🧠", width="content"):
                    with st.container(border=True): 
                        st.text("This is AI msg "*20)

        st.session_state.chat_history.append(Chat(user_input, "This is AI msg"*20))
