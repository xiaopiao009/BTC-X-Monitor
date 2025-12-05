def summarize(posts_dict):
    all_text = ""
    for user, posts in posts_dict.items():
        for p in posts:
            all_text += f"{user}: {p}\n\n"

    # Very simple placeholder summary
    # You can replace this with GPT API later
    summary = f'''
市场情绪：偏中性
潜在风险：BTC 波动加剧、宏观事件不确定性
明日行情方向：横盘 or 小幅震荡
'''

    return summary
