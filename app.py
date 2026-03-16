# # import sys
# # import os

# # sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# # import streamlit as st
# # from backend.predictor import predict_news
# # from backend.utlis import extract_text_from_url, save_history
# # import pandas as pd
# # # import os

# # st.set_page_config(
# #     page_title="TruthLens AI",
# #     page_icon="🔍",
# #     layout="wide"
# # )

# # # ---------- HERO ----------
# # st.title("🔍 TruthLens AI")
# # st.subheader("Real-Time Fake News Detection Platform")

# # tabs = st.tabs(["📝 Text", "🌐 URL", "📊 History"])

# # # ================= TEXT TAB =================
# # with tabs[0]:

# #     news_text = st.text_area("Paste news article or headline")

# #     if st.button("Analyze Text"):

# #         if news_text.strip() == "":
# #             st.warning("Please enter some text")
# #         else:
# #             label, confidence = predict_news(news_text)

# #             if label == "Real News":
# #                 st.success(f"{label} — {confidence:.2f}% confidence")
# #             else:
# #                 st.error(f"{label} — {confidence:.2f}% confidence")

# #             st.progress(int(confidence))

# #             save_history(news_text, label, confidence)


# # # ================= URL TAB =================
# # with tabs[1]:

# #     url = st.text_input("Paste news article URL")

# #     if st.button("Analyze URL"):

# #         try:
# #             text = extract_text_from_url(url)
# #             label, confidence = predict_news(text)

# #             if label == "Real News":
# #                 st.success(f"{label} — {confidence:.2f}% confidence")
# #             else:
# #                 st.error(f"{label} — {confidence:.2f}% confidence")

# #             st.progress(int(confidence))

# #             save_history(url, label, confidence)

# #         except:
# #             st.error("Could not extract article")


# # # ================= HISTORY TAB =================
# # with tabs[2]:

# #     file = "data/history.csv"

# #     if os.path.exists(file):
# #         df = pd.read_csv(file)
# #         st.dataframe(df)
# #     else:
# #         st.info("No history yet")

# import streamlit as st
# from backend.predictor import predict_news
# from backend.utlis import extract_text_from_url, save_history
# import pandas as pd
# import os

# st.set_page_config(
#     page_title="TruthLens AI",
#     page_icon="🔍",
#     layout="wide"
# )

# # ---------- DARK THEME CSS ----------
# st.markdown("""
# <style>

# /* ===== MAIN BACKGROUND ===== */
# .stApp {
#     background-color: #0E1117;
#     color: white;
# }

# /* ===== FORCE ALL TEXT WHITE ===== */
# html, body, [class*="css"]  {
#     color: white !important;
# }

# /* Headings */
# h1, h2, h3, h4, h5, h6 {
#     color: white !important;
# }

# /* Paragraphs & labels */
# p, label, span, div {
#     color: white !important;
# }

# /* Sidebar */
# section[data-testid="stSidebar"] {
#     background-color: #0E1117;
#     color: white;
# }

# /* Inputs */
# textarea, input {
#     background-color: #262730 !important;
#     color: white !important;
#     border: 1px solid #555 !important;
# }

# /* Buttons */
# .stButton > button {
#     background-color: #4CAF50;
#     color: white !important;
#     border-radius: 8px;
#     padding: 0.5em 1em;
# }

# /* Tabs text */
# button[data-baseweb="tab"] {
#     color: white !important;
# }

# /* Dataframe */
# .stDataFrame {
#     background-color: #262730;
#     color: white;
# }

# </style>
# """, unsafe_allow_html=True)

# # ---------- HERO ----------
# st.title("🔍 TruthLens AI")
# st.subheader("Real-Time Fake News Detection Platform")

# tabs = st.tabs(["📝 Text", "🌐 URL", "📊 History"])

# # ================= TEXT TAB =================
# with tabs[0]:

#     news_text = st.text_area("Paste news article or headline")

#     if st.button("Analyze Text"):

#         if news_text.strip() == "":
#             st.warning("Please enter some text")
#         else:
#             label, confidence = predict_news(news_text)

#             if label == "Real News":
#                 st.success(f"{label} — {confidence:.2f}% confidence")
#             else:
#                 st.error(f"{label} — {confidence:.2f}% confidence")

#             st.progress(int(confidence))

#             save_history(news_text, label, confidence)


# # ================= URL TAB =================
# with tabs[1]:

#     url = st.text_input("Paste news article URL")

#     if st.button("Analyze URL"):

#         try:
#             text = extract_text_from_url(url)
#             label, confidence = predict_news(text)

#             if label == "Real News":
#                 st.success(f"{label} — {confidence:.2f}% confidence")
#             else:
#                 st.error(f"{label} — {confidence:.2f}% confidence")

#             st.progress(int(confidence))

#             save_history(url, label, confidence)

#         except:
#             st.error("Could not extract article")


# # ================= HISTORY TAB =================
# with tabs[2]:

#     file = "data/history.csv"

#     if os.path.exists(file):
#         df = pd.read_csv(file)
#         st.dataframe(df, use_container_width=True)

#         # 🔴 DELETE HISTORY BUTTON
#         if st.button("Delete History"):
#             os.remove(file)
#             st.success("History deleted successfully!")
#             st.rerun()

#     else:
#         st.info("No history yet")

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
from backend.predictor import predict_news
from backend.utlis import extract_text_from_url, save_history, check_source
import pandas as pd

st.set_page_config(
    page_title="TruthLens AI",
    page_icon="🔍",
    layout="wide"
)

# ================= DARK THEME CSS =================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #0E1117;
    color: white;
}

/* Force all text white */
html, body, [class*="css"]  {
    color: white !important;
}

/* Headings */
h1, h2, h3, h4, h5, h6 {
    color: white !important;
}

/* Paragraphs and labels */
p, label, span, div {
    color: white !important;
}

/* Tabs text */
button[data-baseweb="tab"] {
    color: white !important;
}

/* Input fields */
textarea, input {
    background-color: #262730 !important;
    color: white !important;
    border: 1px solid #555 !important;
}

/* Placeholder text */
::placeholder {
    color: #cccccc !important;
}

/* Buttons */
.stButton > button {
    background-color: #4CAF50;
    color: white !important;
    border-radius: 8px;
    padding: 0.5em 1em;
}

/* Dataframe styling */
.stDataFrame {
    background-color: #262730;
    color: white !important;
}

</style>
""", unsafe_allow_html=True)

# ================= HEADER =================

st.markdown("<h1 style='color:white;'>🔍 TruthLens AI</h1>", unsafe_allow_html=True)
st.subheader("Real-Time Fake News Detection Platform")

tabs = st.tabs(["📝 Text", "🌐 URL", "📊 History", "📈 Dashboard"])

# ================= TEXT TAB =================

with tabs[0]:

    news_text = st.text_area("Paste news article or headline")

    if st.button("Analyze Text"):

        if news_text.strip() == "":
            st.warning("Please enter text")

        else:

            with st.spinner("Analyzing article..."):

                label, confidence, fake_prob, real_prob = predict_news(news_text)

                if label == "Real News":
                    st.success(f"{label} — {confidence:.2f}% confidence")
                else:
                    st.error(f"{label} — {confidence:.2f}% confidence")

                # Credibility level
                if confidence > 70:
                    st.info("Credibility: High")
                elif confidence > 40:
                    st.warning("Credibility: Medium")
                else:
                    st.error("Credibility: Low")

                # Probability chart
                chart = pd.DataFrame({
                    "Prediction": ["Fake", "Real"],
                    "Probability": [fake_prob, real_prob]
                })

                st.bar_chart(chart.set_index("Prediction"))

                save_history(news_text, label, confidence)

# ================= URL TAB =================

with tabs[1]:

    url = st.text_input("Paste news URL")

    if st.button("Analyze URL"):

        try:

            with st.spinner("Extracting article..."):

                text = extract_text_from_url(url)

                if text is None or text.strip() == "":
                    st.error("Could not extract article")

                else:

                    label, confidence, fake_prob, real_prob = predict_news(text)

                    if label == "Real News":
                        st.success(f"{label} — {confidence:.2f}% confidence")
                    else:
                        st.error(f"{label} — {confidence:.2f}% confidence")

                    source = check_source(url)
                    st.write("Source:", source)

                    chart = pd.DataFrame({
                        "Prediction": ["Fake", "Real"],
                        "Probability": [fake_prob, real_prob]
                    })

                    st.bar_chart(chart.set_index("Prediction"))

                    save_history(url, label, confidence)

        except:
            st.error("Could not extract article")

# ================= HISTORY TAB =================

with tabs[2]:

    file = "data/history.csv"

    if os.path.exists(file):

        df = pd.read_csv(file)

        st.dataframe(df, use_container_width=True)

        if st.button("Delete History"):

            os.remove(file)
            st.success("History deleted successfully!")
            st.rerun()

    else:

        st.info("No history yet")

# ================= DASHBOARD TAB =================

with tabs[3]:

    file = "data/history.csv"

    if os.path.exists(file):

        df = pd.read_csv(file)

        total = len(df)

        column = "label" if "label" in df.columns else "result"

        fake = len(df[df[column] == "Fake News"])
        real = len(df[df[column] == "Real News"])

        st.metric("Total Articles Checked", total)
        st.metric("Fake News Detected", fake)
        st.metric("Real News Detected", real)

        chart = pd.DataFrame({
            "Type": ["Fake", "Real"],
            "Count": [fake, real]
        })

        st.bar_chart(chart.set_index("Type"))

    else:

        st.info("No analytics yet")

