# import pandas as pd
# import os
# from newspaper import Article
# from datetime import datetime


# def extract_text_from_url(url):
#     article = Article(url)
#     article.download()
#     article.parse()
#     return article.text


# def save_history(text, label, confidence):

#     os.makedirs("data", exist_ok=True)

#     file = "data/history.csv"

#     new_row = {
#         "timestamp": datetime.now(),
#         "text": text[:200],
#         "result": label,
#         "confidence": confidence
#     }

#     df_new = pd.DataFrame([new_row])

#     if os.path.exists(file):
#         df_old = pd.read_csv(file)
#         df = pd.concat([df_old, df_new])
#     else:
#         df = df_new

#     df.to_csv(file, index=False)
import pandas as pd
import os
from newspaper import Article
from datetime import datetime
from urllib.parse import urlparse


def extract_text_from_url(url):

    article = Article(url)
    article.download()
    article.parse()

    return article.text


# --------------------------
# SOURCE CHECK
# --------------------------

trusted_sources = [
    "bbc.com",
    "cnn.com",
    "reuters.com",
    "ndtv.com",
    "msn.com",
    "theguardian.com"
]


def check_source(url):

    domain = urlparse(url).netloc

    for source in trusted_sources:

        if source in domain:
            return "Trusted Source"

    return "Unknown Source"


# --------------------------
# HISTORY SAVE
# --------------------------

def save_history(text, label, confidence):

    os.makedirs("data", exist_ok=True)

    file = "data/history.csv"

    new_row = {
        "timestamp": datetime.now(),
        "text": text[:200],
        "label": label,
        "confidence": confidence
    }

    df_new = pd.DataFrame([new_row])

    if os.path.exists(file):

        df_old = pd.read_csv(file)
        df = pd.concat([df_old, df_new])

    else:

        df = df_new

    df.to_csv(file, index=False)