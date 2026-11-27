from flask import Flask,render_template

app = Flask(__name__)

@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    name="my name is abishek!"
    fruits=["apple","banana","mango"]
    return render_template('about.html',
            names=name,fruits=fruits)

@app.route("/contact")
def contact():
    return  render_template('contact.html')

if __name__ == "__main__":
    app.run(debug=True)