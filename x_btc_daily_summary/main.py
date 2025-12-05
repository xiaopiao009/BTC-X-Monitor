from fetch_x_posts import fetch_latest_posts
from summarizer import summarize
from send_email import send_email

def main():
    posts = fetch_latest_posts()
    summary = summarize(posts)
    send_email(summary)
    print("完成：已发送总结到邮箱！")

if __name__ == "__main__":
    main()
