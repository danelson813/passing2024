# passing2024/main.py

# import requests
import pandas as pd

# from bs4 import BeautifulSoup as bs
from pathlib import Path

from helpers.utils import make_db

filepath = Path.cwd() / "passing.csv"
dbpath = Path.cwd() / "passing_db.db"
url = "https://www.pro-football-reference.com/years/2024/passing.htm"
# soup = get_soup(url)
tables = pd.read_html(url, index_col=0)
print(len(tables))
df = tables[0]
print(df.info())
print(df.columns)
df.to_csv(filepath)
make_db(df, dbpath)
