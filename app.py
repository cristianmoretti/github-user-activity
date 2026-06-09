import streamlit as st 
import requests 
import pandas as pd 

st.set_page_config(page_title="GitHub User Activity", page_icon=":octocat:", layout="wide")
st.title("GitHub User Activity")
st.write("Check user activities on GitHub by searching on the search bar below.")

user = st.text_input("Search GitHub User", width=1000)
search_button = st.button("Search", help = "Enter GitHub username")

if search_button: 
    try: 
        response = requests.get(f"https://api.github.com/users/{user}/events")
        content = response.json()
        if len(content) == 0: 
            st.warning(f"User {user} not exists or has no public activity.")
        else: 
            events = []
            repos = []
            urls = []
            dates = []
            for event in content: 
                event_type = event["type"]
                repo_name = event["repo"]["name"]
                repo_url = event["repo"]["url"]
                operation_date = event["created_at"]
                events.append(event_type)
                repos.append(repo_name)
                urls.append(repo_url)
                dates.append(operation_date)
            events_df = pd.DataFrame({
                "Event Type": events,
                "Repository Name": repos,
                "Repository URL": urls,
                "Operation Date": dates
            })
            st.dataframe(events_df)
    except Exception as e: 
        st.error(f"An error occurred: {e}")