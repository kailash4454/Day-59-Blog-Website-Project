from flask import Flask, render_template, request
import requests
import smtplib

YOUR_EMAIL = "kailashsingh2203@gmail.com"
APP_PASSWORD = "cpfr rgjz cjcm ooak"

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

@app.route("/contact", methods=["GET", "POST"])
def contact_us():
    print(request.method)
    if request.method == "POST":
        data = request.form
        send_mail(data["username"], data["email"], data["phone"], data["message"])
        return render_template("contact.html", msg_sent=True)
    return render_template("contact.html", msg_sent=False)

def send_mail(name, email, phone, message):
    message = f"Subject: New Message \n\nName: {name} \nEmail: {email} \nPhone: {phone} \nMessage: {message}"

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=YOUR_EMAIL, password=APP_PASSWORD)
        connection.sendmail(from_addr=YOUR_EMAIL,
                            to_addrs=YOUR_EMAIL,
                            msg=message
                            )


@app.route("/post/<int:blog_id>")
def get_post(blog_id):
    blog_article = None
    for blog in all_posts:
        if blog['id'] == blog_id:
            blog_article = blog

    return render_template("post.html", blog=blog_article)


if __name__ == "__main__":
    app.run(debug=True)