import streamlit as st

# -----------------------------------------Page Config--------------------------------------------
icons = {
    "Home": "🏠",
    "Data Analytics": "📊",
    "Data Visualization": "📈",
    "AI Assistant" : "🧠"
}
st.session_state.icon_dict = icons

st.session_state.page = "Home"
st.set_page_config(page_title=f"{st.session_state.page} | Data Lens AI", 
                   page_icon=st.session_state.icon_dict.get(st.session_state.page), 
                   initial_sidebar_state="expanded", 
                   layout='wide')

pages = {
    "Main" : [
        st.Page("home.py", title="Home"),
        st.Page("pages/data_analytics.py", title="Data Analytics"),
        st.Page("pages/data_visualization.py", title="Data Visualization"),
        st.Page("pages/ai_assistant.py", title="AI Assistant")
    ]
}
pg = st.navigation(pages, position="hidden")

# -----------------------------------------SideBar------------------------------------------------
with st.sidebar:
    st.title("- Configuration -", text_alignment='center')

    with st.container(border=True):
        st.subheader(":blue[Model : ]")
        default_api_key = ""
        try:
            default_api_key = st.secrets.api_key.GOOGLE_API_KEY
        except Exception:
            pass

        GOOGLE_API_KEY = st.text_input(
            label=":green[Enter Google API Key : ]",
            type='password'
        ) or default_api_key

        model_name = st.selectbox(
            label=":green[Select Model Name : ]",
            options=['gemini-3.5-flash-lite', 'gemini-3.5-flash', 'gemini-3.1-flash-lite'],
            index=0
        )


    def clear_cache():
        st.cache_data.clear()
        st.cache_resource.clear()
        

    with st.container(border=True):
        st.subheader(":blue[Data : ]")
        uploaded_file = st.file_uploader(
            label=":green[Upload database : ]",
            type=['csv', 'xls', 'xlsx', 'db', 'sqlite', 'json', 'txt'],
            on_change=clear_cache,
            accept_multiple_files=False
            )

# -------------------------------------------------Pages----------------------------------------------------------

if pg.title == "Home":
    with st.container(horizontal_alignment='center', vertical_alignment='center', height=700, border=False, width="stretch"):
        st.title("Data Lens AI &nbsp;|&nbsp; :rainbow[Smart Data Analysis & Insights]", text_alignment='center')

        st.text("Welcome to Data Lens AI - your intelligent data analysis companion. Upload your datasets, " \
            "explore meaningful patterns, create interactive visualizations, and uncover valuable insights with the power " \
            "of AI. Whether you're analyzing simple spreadsheets or complex datasets, DataLens AI makes data exploration " \
            "easier, smarter, and more accessible.", 
            text_alignment='center',
            width=1300)

        st.write(" ")
        st.write(" ")

        with st.container(border=False, horizontal=True, horizontal_alignment='center', vertical_alignment='center',):
            if st.button("Data Analytics", type='primary'):
                st.switch_page("pages/data_analytics.py")

            if st.button("Data Visualization", type='primary'):
                st.switch_page("pages/data_visualization.py")

            if st.button("AI Assistant", type='primary'):
                st.switch_page("pages/ai_assistant.py")

if pg.title != "Home":
    st.session_state.page = pg.title
    pg.run()