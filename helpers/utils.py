import bs4
import pandas as pd
import requests
from bs4 import BeautifulSoup as bs
from pathlib import Path
import duckdb


def get_soup(url_: str) -> bs4.BeautifulSoup:
    page = requests.get(url_)
    soup = bs(page.content, "html.parser")
    return soup


def make_db(df_: pd.DataFrame, dbpath: Path) -> None:
    """
    Takes a pandas DataFrame and saves it to a duckdb database

    :param df_: a pd.DataFrame
    :return: None
    """
    conn = duckdb.connect()
    q1 = """
        CREATE TABLE passing 
        AS SELECT * FROM df_;
    """
    conn.sql(q1)
    test = conn.sql("""SELECT * FROM passing;""").to_df()
    print(test.info())
