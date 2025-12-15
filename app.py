from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return "Welcome to My Flask App!"

@app.route("/about")
def about():
    return "This is the About page."

@app.route("/contact")
def contact():
    return "Contact us at contact@example.com"

@app.route("/user/<username>")
def user(username):
    return f"Hello, {username}"

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name")
    email = request.form.get("email")
    return jsonify({
            "message" : "Data received",
            "name" : name,
            "email" : email
        }), 201
    
@app.errorhandler(404)
def pageNotFound(error):
    return "Page not found, buddy!", 404


if __name__ == "__main__":
    app.run(debug=True)