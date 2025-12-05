import tweepy
from config import *

def fetch_latest_posts():
    auth = tweepy.OAuth1UserHandler(API_KEY, API_SECRET, ACCESS_TOKEN, ACCESS_SECRET)
    api = tweepy.API(auth)

    results = {}
    for name in X_ACCOUNTS:
        tweets = api.user_timeline(screen_name=name, count=5, tweet_mode="extended")
        results[name] = [t.full_text for t in tweets]

    return results
