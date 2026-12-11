
import os
import xmlrpc.client

LOGIN_EMAIL = os.environ["FC2_LOGIN_EMAIL"]
PASSWORD = os.environ["FC2_PASSWORD"]

ENDPOINT = "http://blog.fc2.com/xmlrpc.php"

def main():
    print("FC2 XML-RPC 認証テスト開始")

    server = xmlrpc.client.ServerProxy(
        ENDPOINT,
        allow_none=True
    )

    print("FC2にブログ情報を問い合わせます")

    blogs = server.blogger.getUsersBlogs(
        "",
        LOGIN_EMAIL,
        PASSWORD
    )

    print("認証成功！")
    print("取得したブログ情報:")

    for blog in blogs:
        print("ブログ名:", blog.get("blogName"))
        print("ブログID:", blog.get("blogid"))
        print("ブログURL:", blog.get("url"))

if __name__ == "__main__":
    main()