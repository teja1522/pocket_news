#!/usr/bin/env python
# coding: utf-8


import os
from google import genai
import ast
from dotenv import load_dotenv

load_dotenv()


class GenAI:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        self.client = genai.Client(api_key = api_key)

    def summarize(self, text):
        json_format = """
        {
        "title": "short subject line",
        "html": "<h1>...</h1>..."
        }
        """
        
        prompt = f"""
        Summarize given news into categories and provide categorical summary.
        Highlight if any two articles are related from same category and from other.

        Return in following format to use as Python dictionary object.
        {json_format}

        News:
        {text}

        HTML for Gmail should contain all the formatting possible, include tables if needed.
        Return ONLY a Python dictionary literal.
        Do NOT wrap the output in code fences.
        Do NOT add ```python or ```json.
        Include published dates of articles in summary.
        Keep summary around given news.
        """
        interaction = self.client.interactions.create(
            model="gemini-3.5-flash",
            input=prompt
        )
        result = ast.literal_eval(interaction.output_text)
        title = result.get("title", "No title")
        html = result.get("html", "No HTML content")
        return title, html

