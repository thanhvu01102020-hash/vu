import streamlit as st
import json
import os
from datetime import datetime

# --- C?U H?NH GIAO DI?N ---
st.set_page_config(page_title="AI Prompt Studio", layout="wide", initial_sidebar_state="expanded")

# CSS tùy ch?nh ð? giao di?n gi?ng Canva (màu s?c hi?n ð?i, bo góc)
st.markdown("""
    <style>
    .stApp { background-color: #F8F9FA; }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        background-color: #7F56D9;
        color: white;
        font-weight: bold;
        border: none;
        padding: 0.5rem;
    }
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        border-radius: 8px;
        border: 1px solid #D0D5DD;
    }
    .st-emotion-cache-16idsys p { font-weight: bold; color: #344054; }
    </style>
    """, unsafe_allow_html=True)

# --- X? L? L?CH S? (FILE JSON) ---
HISTORY_FILE = "prompt_history.json"

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            try: return json.load(f)
            except: return []
    return []

def save_to_history(entry):
    history = load_history()
    history.insert(0, entry)
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=4, ensure_ascii=False)

# --- GIAO DI?N SIDEBAR (L?CH S?) ---
with st.sidebar:
    st.title("?? L?ch s?")
    history_data = load_history()
    if not history_data:
        st.info("Chýa có b?n lýu nào.")
    for idx, item in enumerate(history_data):
        with st.expander(f"?? {item.get('timestamp')}"):
            st.json(item)
    
    if st.button("?? Xóa l?ch s?"):
        if os.path.exists(HISTORY_FILE):
            os.remove(HISTORY_FILE)
            st.rerun()

# --- GIAO DI?N CHÍNH ---
st.title("? AI Image Prompt Generator")
st.caption("?ng d?ng t?o c?u trúc JSON chu?n cho mô h?nh AI t?o ?nh")

col1, col2 = st.columns([1.5, 1], gap="large")

with col1:
    st.subheader("?? C?u h?nh nhân v?t & B?i c?nh")
    
    # Gom nhóm theo Tabs cho g?n
    tab1, tab2, tab3 = st.tabs(["Ch? th?", "Tý th? & Ð?", "B?i c?nh & K? thu?t"])
    
    with tab1:
        s_desc = st.text_area("Mô t? nhân v?t (Subject)", "Young Asian woman, casual everyday aesthetic.")
        c1, c2 = st.columns(2)
        s_age = c1.text_input("Ð? tu?i", "Early 20s")
        s_makeup = c2.text_input("Trang ði?m", "Light East Asian beauty style")
        h_style = st.text_input("Ki?u tóc", "Black, tied up/back, soft curtain bangs")

    with tab2:
        p_overall = st.text_area("Tý th? (Pose)", "Both arms raised, hands tucked behind the neck.")
        b_frame = st.text_input("Khung h?nh (Body frame)", "Hourglass, prominent curves.")
        c_top = st.text_input("Trang ph?c trên", "Beige/Nude ribbed knit dress.")

    with tab3:
        bg_set = st.text_input("B?i c?nh (Setting)", "Supermarket moving walkway.")
        p_angle = st.selectbox("Góc ch?p", ["Slight low angle", "Eye level", "Top down"])
        p_ratio = st.text_input("T? l? khung h?nh", "9:16")
        v_story = st.text_input("Vibe/Câu chuy?n", "Late night grocery run.")

    # T?o c?u trúc JSON ðúng m?u c?a b?n
    current_json = {
        "subject": {
            "description": s_desc,
            "age": s_age,
            "face": {"makeup": s_makeup}
        },
        "hair": {"style": h_style},
        "body": {"frame": b_frame},
        "pose": {"overall": p_overall},
        "clothing": {"top": {"details": c_top}},
        "background": {"setting": bg_set},
        "photography": {"angle": p_angle, "aspect_ratio": p_ratio},
        "the_vibe": {"story": v_story},
        "timestamp": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    }

    if st.button("?? LÝU B?N THI?T K?"):
        save_to_history(current_json)
        st.success("Ð? lýu v?nh vi?n vào l?ch s?!")
        st.rerun()

with col2:
    st.subheader("?? K?t qu? JSON")
    st.code(json.dumps(current_json, indent=4, ensure_ascii=False), language='json')
    st.download_button("?? T?i file JSON", json.dumps(current_json, indent=4), file_name="prompt.json")