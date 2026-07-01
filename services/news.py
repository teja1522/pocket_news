#!/usr/bin/env python
# coding: utf-8


import os
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()


class NewsService:
    def __init__(self):
        self.api_key = os.getenv("NEWSAPI_KEY")
        self.base_url = "https://newsapi.org/v2/everything"

    def fetch_news(self, news_pref, page_size=10):
        params = {
            "q": news_pref,
            "pageSize": page_size,
            "apiKey": self.api_key
        }
        response = requests.get(self.base_url, params=params)
        if response.status_code == 200:
            data = response.json()
            articles = data.get("articles", [])
            dates = [
                datetime.fromisoformat(article["publishedAt"].replace("Z", "+00:00"))
                for article in articles
            ]
            min_date = min(dates) if dates else None
            max_date = max(dates) if dates else None

            return {
            "articles": articles,
            "status": data.get("status"),
            "min_date": min_date.strftime("%Y-%m-%d"),
            "max_date": max_date.strftime("%Y-%m-%d"),
            "total_results": data.get("totalResults")
            }
    
    def news_for_ai(self, articles):
        news_text = []
        for article in articles:
            news_text.append(
                f"Title: {article['title']}\n Description: {article['description']}\nPublished On: {article.get('publishedAt')[:10]}")
        return "\n\n".join(news_text)

# In[ ]:


# service = NewsService()
# data = service.fetch_news("data science")
# data.get("total_results")

# In[ ]:


# articl = data.get("articles")
# news_text = []
# for article in articl:
#     title = article.get('title')
#     a = article.get('publishedAt')
#     print(title, a, type(a))
#     # news_text.append(f"Title: {article['title']}\n Description: {article['description']}\nPublished At: {article.get('publishedAt').strftime('%Y-%m-%d')}")
#     # print("\n\n".join(news_text))

# In[ ]:


# ai_news = service.news_for_ai(data.get("articles"))
# ai_news

# In[ ]:



