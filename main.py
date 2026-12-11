
import os
import xmlrpc.client

BLOG_ID = os.environ["FC2_BLOG_ID"]
USERNAME = os.environ["FC2_LOGIN_EMAIL"]
PASSWORD = os.environ["FC2_PASSWORD"]

ENDPOINT = "http://blog.fc2.com/xmlrpc.php"


def main():
    print("FC2 XML-RPC テスト開始")

    server = xmlrpc.client.ServerProxy(
        ENDPOINT,
        allow_none=True
    )

    post_data = {
        "title": "FC2自動投稿テスト",
        "description": "<p>XML-RPCによるテスト投稿です。</p>",
        "categories": ["日記"],
        "mt_keywords": "テスト,自動投稿",
    }

    # 最初は下書き保存
    publish = False

    post_id = server.metaWeblog.newPost(
        BLOG_ID,
        USERNAME,
        PASSWORD,
        post_data,
        publish
    )

    print("投稿成功 ID:", post_id)


if __name__ == "__main__":
    main()
