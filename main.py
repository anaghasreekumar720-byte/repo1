import feedparser

feeds = [
    "http://feeds.bbci.co.uk/news/rss.xml",
    "https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml",
    "https://www.reuters.com/rssFeed/topNews"
]

def get_news():
    news_list = []

    for url in feeds:
        feed = feedparser.parse(url)

        for entry in feed.entries[:5]:
            news_list.append({
                "title": entry.title,
                "link": entry.link,
                "published": entry.get("published", "No time"),
                "source": feed.feed.get("title", "Unknown")
            })

    return news_list

def build_email(news_list):
    html = """
    <html>
    <body>
    <h2>📰 Morning News Digest</h2>
    <hr>
    """

    for news in news_list:
        html += f"""
        <h3>{news['title']}</h3>
        <p><b>Source:</b> {news['source']}</p>
        <p><b>Published:</b> {news['published']}</p>
        <a href="{news['link']}">Read more</a>
        <hr>
        """

    html += "</body></html>"
    return html

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def send_email(html_content):
    sender = "anaghasreekumar720@gmail.com"
    password = "odnj ozjx zqae lprb"   # NOT normal password
    receiver = "abhinavsreekumar67@gmail.com"

    msg = MIMEMultipart("alternative")
    msg["Subject"] = "📰 Morning News Digest"
    msg["From"] = sender
    msg["To"] = receiver

    msg.attach(MIMEText(html_content, "html"))

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender, password)
    server.sendmail(sender, receiver, msg.as_string())
    server.quit()
    
def main():
    news = get_news()
    html = build_email(news)
    send_email(html)

if __name__ == "__main__":
    main()