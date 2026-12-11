
import os
import xmlrpc.client
from datetime import datetime, timezone, timedelta

BLOG_ID = os.environ["FC2_BLOG_ID"]
LOGIN_EMAIL = os.environ["FC2_LOGIN_EMAIL"]
PASSWORD = os.environ["FC2_PASSWORD"]

ENDPOINT = "http://blog.fc2.com/xmlrpc.php"

def main():
    print("FC2 XML-RPC 接続テスト開始")

    server = xmlrpc.client.ServerProxy(
        ENDPOINT,
        allow_none=True
    )

    jst = timezone(timedelta(hours=9))
    now = datetime.now(jst).strftime("%Y-%m-%d %H:%M")

    article = {
        "title": "FC2自動投稿テスト",
        "description": (
            "<p>FC2ブログのXML-RPC自動投稿テストです。</p>"
            f"<p>テスト日時：{now}</p>"
        ),
        "categories": [],
    }

        print("記事を投稿します")

    result = server.metaWeblog.newPost(
        BLOG_ID,
        LOGIN_EMAIL,
        PASSWORD,
        article,
        True
    )

    print("投稿成功")
    print("記事ID:", result)

if __name__ == "__main__":
    main()
