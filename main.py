import requests
import streamlit as st
import sendmail

topic = "tesla"
api_key = "50ad419e81d84a69851d617bb30abdd7"
url = ("https://newsapi.org/v2/everything?"
       f"q={topic}&"
       "from=2025-12-02&"
       "sortBy=publishedAt&"
       "apiKey=50ad419e81d84a69851d617bb30abdd7&"
       "language=en")

# Make a request
request = requests.get(url)

# Create a Dictionary
content = request.json()
#print(content['articles'])
# Accessing the article
#message = f"""{content['articles']}"""

st.title("News API App")
st.info("Get news sent to your email that you enter below.")
body = "Subject: Today's News\n\n"
with st.form(key='sendmail_form'):
    user = st.text_input("Enter your email :", key="receiver")
    submit = st.form_submit_button("Send", key="send")
    if submit:
        for article in content['articles']:
            title = article.get('title')
            description = article.get('description') or "No description available."
            url = article.get('url') or ""

            if title:
                body += f"{title}\n{description}\n{url}\n\n"

        body = body.encode('utf-8')
        sendmail.send_mail(message=body, receiver=user)

        st.success("Email sent successfully")