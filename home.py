import streamlit as st
import pandas as pd
import base64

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
                   initial_sidebar_state="collapsed", 
                   layout='wide')


def set_main_bg(image_path: str):
    with open(image_path, "rb") as f:
        encoded_string = base64.b64encode(f.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: linear-gradient(rgba(0, 0, 0, 0.7), rgba(0, 0, 0, 0.7)), url("data:image/png;base64,{encoded_string}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
set_main_bg("assets/main_bg.png")

def set_side_bg(image_path: str):
    with open(image_path, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read()).decode()

    st.markdown(
        f"""
        <style>
        [data-testid="stSidebar"] {{
            background-image: linear-gradient(rgba(0, 0, 0, 0), rgba(0, 0, 0, 0)), url("data:image/png;base64,{encoded_string}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            border-right: 1px solid #1677FF;
            box-shadow: 2px 0 10px rgba(22, 119, 255, 0.25);
            
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
set_side_bg("assets/side_bg.png")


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

    if "df" not in st.session_state:
        st.session_state.df = None
    if "file" not in st.session_state:
        st.session_state.file = None


    with st.container(border=True):
        st.subheader(":blue[Data : ]")
        uploaded_file = st.file_uploader(
            label=":green[Upload database : ]",
            type=['csv', 'xls', 'xlsx', 'db', 'sqlite', 'json', 'txt'],
            accept_multiple_files=False,
        )

        if uploaded_file:
            st.session_state.file = uploaded_file

        if session_file := st.session_state.file:
            name: str = session_file.name.lower()

            if name.endswith(".csv"):
                df = pd.read_csv(session_file)
            elif name.endswith((".xlsx", ".xls")):
                df = pd.read_excel(session_file)
            elif name.endswith(".json"):
                df = pd.read_json(session_file)
            elif name.endswith(".txt"):
                df = pd.read_csv(session_file, sep=",", engine="python")
            
            elif name.endswith((".db", ".sqlite")):
                import sqlite3
                conn = sqlite3.connect(":memory:")
                conn.deserialize(session_file.getvalue())
                tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table';", conn)

                selected_table = st.selectbox(":green[Select table :]", tables)

                df = pd.read_sql(f"SELECT * from {selected_table}", conn)
                df.name = selected_table

            if not name.endswith((".db", ".sqlite")):
                df.name = name
            
            
            st.session_state.df = df
        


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