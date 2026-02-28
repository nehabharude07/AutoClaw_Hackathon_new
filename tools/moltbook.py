import datetime

def post_update(message):
    timestamp = datetime.datetime.now().isoformat()
    with open("moltbook_log.txt", "a") as f:
        f.write(f"[{timestamp}] {message}\n")
    return "Posted to Moltbook"