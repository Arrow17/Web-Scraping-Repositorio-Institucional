import argparse

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://repositorio.untrm.edu.pe/handle/20.500.14077/1130/recent-submissions"
PAGE_SIZE = 20


def text(node, tag, cls):
    found = node.find(tag, cls)
    return found.get_text(strip=True) if found else None


def scrape_page(offset: int) -> list[dict]:
    response = requests.get(BASE_URL, params={"offset": offset}, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "lxml")
    return [
        {
            "title": text(item, "h4", "artifact-title"),
            "info": text(item, "div", "artifact-info"),
            "abstract": text(item, "div", "artifact-abstract"),
            "offset": offset,
        }
        for item in soup.find_all("div", "artifact-description")
    ]


def scrape(start: int, pages: int) -> pd.DataFrame:
    rows = [row for page in range(pages) for row in scrape_page(start + page * PAGE_SIZE)]
    return pd.DataFrame(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--pages", type=int, default=1)
    parser.add_argument("--output", default="tesis.xlsx")
    args = parser.parse_args()
    df = scrape(args.start, args.pages)
    df.to_excel(args.output, index=False)
    print(f"{len(df)} registros guardados en {args.output}")
