# --- Imports at top
import feedparser   # <-- add this import (install via: pip install feedparser)

# ... (rest of your existing code above remains same)


# --- Related Market News Section
st.markdown("---")
st.header(f"📰 Latest News related to {selected_index}")

@st.cache_data(ttl=300)
def get_related_news(query):
    """Fetch top financial headlines related to query using Google News RSS."""
    url = f"https://news.google.com/rss/search?q={query}+stock+india&hl=en-IN&gl=IN&ceid=IN:en"
    feed = feedparser.parse(url)
    articles = []
    for entry in feed.entries[:8]:  # get top 8 headlines
        articles.append({
            "title": entry.title,
            "link": entry.link,
            "published": entry.published if "published" in entry else ""
        })
    return pd.DataFrame(articles)

# --- Fetch & Display news
news_df = get_related_news(selected_index)
if news_df.empty:
    st.info("No news found right now. Try again later.")
else:
    for _, row in news_df.iterrows():
        st.markdown(f"**[{row['title']}]({row['link']})**")
        st.caption(f"🕒 {row['published']}")
        st.markdown("---")
