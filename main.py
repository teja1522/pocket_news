#!/usr/bin/env python
# coding: utf-8


from services.news import NewsService
from services.genai import GenAI
from services.email import Email
from dotenv import load_dotenv

load_dotenv()



news_pref = '"data science" OR "ai" OR "machine learning"'
to_email = ""


def main():
    news = NewsService()
    genai = GenAI()
    email = Email()

    # Fetch news articles
    news_data = news.fetch_news(news_pref, page_size=25)
    print(f"Fetched {len(news_data.get('articles', []))} articles for '{news_pref}' from {news_data.get('min_date')} to {news_data.get('max_date')}.")
    news_articles = news_data.get("articles", [])

    ai_prompt_text = news.news_for_ai(news_articles)
    print(f"Generated AI prompt text with {len(ai_prompt_text)} characters.")

    subject, summary_html = genai.summarize(ai_prompt_text)
    print(f"Generated HTML for sending email with subject: {subject}")

    email.send_email(to_email, subject, summary_html)
    print(f"Email sent to {to_email}")


if __name__ == "__main__":
    main()




