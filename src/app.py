import streamlit as st
import requests
from concurrent.futures import ThreadPoolExecutor

HEADERS = {"User-Agent": "Mozilla/5.0"}


def format_url(url: str):
    if url.startswith("https://"):
        url = url.removeprefix("https://")
    elif url.startswith("http://"):
        url = url.removeprefix("http://")

    if url.startswith("www."):
        url = url.removeprefix("www.")

    return "https://www." + url


def check_site(url):
    try:
        response = requests.get(url.strip(), headers=HEADERS, timeout=5)
        return url, "Online" if response.ok else f"Error: {response.status_code}"
    except Exception:
        return url, "Offline"


st.set_page_config(page_title="Site Checker", page_icon="🌐")

st.title("Website Availability Dashboard")
st.write("Enter the URLs you want to monitor below (one per line).")

default_urls = [
    "google.com",
    "quera.org",
]

url_input = st.text_area("URLs to check:", value="\n".join(default_urls), height=150)
urls = [u for u in url_input.split("\n") if u.strip()]
urls = list(map(format_url, urls))

if st.button("Run Availability Check", type="primary"):
    with st.spinner("Checking websites..."):
        with ThreadPoolExecutor() as executor:
            results = list(executor.map(check_site, urls))

        st.subheader("Results")

        display_data = [{"Website": url, "Status": status} for url, status in results]

        st.table(display_data)

        online_count = sum(1 for _, status in results if status == "Online")
        st.success(f"Checks complete! {online_count} / {len(urls)} sites are online.")
