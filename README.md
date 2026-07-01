<h1 align="center">📨 Pocket News</h1>

<p align="center">
  <em>A lightweight automated news summarizer powered by Python, Gemini, and email delivery.</em>
</p>

<hr/>

<h2>🚀 Overview</h2>
<p>
Pocket News is a simple automation tool that fetches the latest AI/Data Science/Machine Learning news, summarizes it using Google Gemini, and sends a clean HTML email digest to your inbox.
</p>

<p>
It is designed to be:
</p>

<ul>
  <li><strong>Minimal</strong> — only a few Python files</li>
  <li><strong>Modular</strong> — separate services for news, AI summarization, and email</li>
  <li><strong>Automatable</strong> — can be scheduled via cron, GitHub Actions, or Windows Task Scheduler</li>
</ul>

<hr/>

<h2>📁 Project Structure</h2>

<pre>
pocket_news/
│
├── main.py
├── requirements.txt
├── .gitignore
│
└── services/
    ├── news.py
    ├── genai.py
    └── email.py
</pre>

<p>
Only the essential <code>.py</code> files are included in the repository — notebooks, cache folders, and environment files are intentionally excluded.
</p>

<hr/>

<h2>🔧 Installation</h2>

<p>Clone the repository:</p>

<pre>
git clone https://github.com/teja1522/pocket_news.git
cd pocket_news
</pre>

<p>Install dependencies:</p>

<pre>
pip install -r requirements.txt
</pre>

<hr/>

<h2>🔑 Environment Variables</h2>

<p>Create a <code>.env</code> file in the project root with the following keys:</p>

<pre>
NEWS_API_KEY=
GEMINI_API_KEY=
EMAIL_USER=
EMAIL_PASS=
</pre>

<p>
These values are required for:
</p>

<ul>
  <li>Fetching news (NewsAPI)</li>
  <li>Summarizing content (Google Gemini)</li>
  <li>Sending email (SMTP)</li>
</ul>

<hr/>

<h2>▶️ Running Pocket News</h2>

<p>Simply execute:</p>

<pre>
python main.py
</pre>

<p>
This will:
</p>

<ol>
  <li>Fetch the latest news based on your query</li>
  <li>Generate a summary using Gemini</li>
  <li>Send the digest to your configured email</li>
</ol>

<hr/>

<h2>🧩 Services Explained</h2>

<h3>📡 <code>news.py</code></h3>
<p>Handles fetching articles from NewsAPI and formatting them for the AI model.</p>

<h3>🧠 <code>genai.py</code></h3>
<p>Uses Google Gemini to summarize the news into a clean HTML digest.</p>

<h3>📧 <code>email.py</code></h3>
<p>Sends the generated HTML summary via SMTP.</p>

<hr/>

<h2>📬 Example Output</h2>
<p>
You will receive an email containing:
</p>

<ul>
  <li>Headline summaries</li>
  <li>Key insights</li>
  <li>Clean HTML formatting</li>
</ul>

<hr/>

<h2>🛠️ Future Enhancements</h2>
<ul>
  <li>Daily scheduled delivery using GitHub Actions</li>
  <li>Multiple topic support</li>
  <li>Markdown + HTML hybrid formatting</li>
  <li>Slack/Discord delivery options</li>
</ul>

<hr/>

<h2>🤝 Contributing</h2>
<p>
Feel free to fork the repo and submit pull requests. Suggestions and improvements are welcome!
</p>

<hr/>

<h2>📄 License</h2>
<p>
This project is open-source and available under the MIT License.
</p>

<hr/>

<p align="center">
  <strong>Made with ❤️ by Raviteja</strong>
</p>
