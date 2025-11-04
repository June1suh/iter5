
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('home.html')


@app.route("/contact")
def contact():
    contacts = {
        "email": "JSuh27@nmhschool.org",
        "github": "June1suh",  
        "phone": None          
    }
    is_student = True
    return render_template("contact.html", contacts=contacts, is_student=is_student)

@app.route("/about")
def about():
    author = "June"
    bio = "I am a student interested in web apps and data."
    favorite_lang = "Python"
    interests = ["Web development", "Data", "Automation"]
    return render_template("about.html", name=author, bio=bio, favorite_lang=favorite_lang, interests=interests)

if __name__ == "__main__":
    app.run(debug=True)
