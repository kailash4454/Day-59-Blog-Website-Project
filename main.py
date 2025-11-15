from flask import Flask, render_template
import requests

npoint_api_url = "https://api.npoint.io/5bf481880e580671ea83"
response = requests.get(npoint_api_url)
all_posts = response.json()


app = Flask(__name__)

@app.route("/")
def get_all_posts():
    return render_template("index.html", posts=all_posts)

@app.route("/about")
def about_info():
    return render_template("about.html")

@app.route("/contact")
def contact_us():
    return render_template("contact.html")

@app.route("/post/<int:blog_id>")
def get_post(blog_id):
    blog_article = None
    for blog in all_posts:
        if blog['id'] == blog_id:
            blog_article = blog

    return render_template("post.html", blog=blog_article)


if __name__ == "__main__":
    app.run(debug=True)