from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

BOOKS_FILE = "books.json"
ADMIN_PASSWORD = "admin123"   # you can change this

# ----------------- Helper Functions -----------------
def load_books():
    if not os.path.exists(BOOKS_FILE):
        return []
    with open(BOOKS_FILE, "r") as f:
        return json.load(f)

def save_books(books):
    with open(BOOKS_FILE, "w") as f:
        json.dump(books, f, indent=4)

# ----------------- Routes -----------------
@app.route("/")
def index():
    return render_template("index.html")

# ----------------- Admin -----------------
@app.route("/admin", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        password = request.form["password"]
        if password == ADMIN_PASSWORD:
            return redirect(url_for("admin_panel"))
    return render_template("admin_login.html")

@app.route("/admin_panel", methods=["GET", "POST"])
def admin_panel():
    books = load_books()

    if request.method == "POST":
        title = request.form["title"]
        books.append({"title": title, "borrowed": False, "borrowed_by": ""})
        save_books(books)

    return render_template("admin_panel.html", books=books)

@app.route("/delete/<int:index>")
def delete_book(index):
    books = load_books()
    books.pop(index)
    save_books(books)
    return redirect(url_for("admin_panel"))

# ----------------- User -----------------
@app.route("/user", methods=["GET", "POST"])
def user_panel():
    books = load_books()
    username = ""

    if request.method == "POST":
        username = request.form["username"]
        action = request.form["action"]
        book_index = int(request.form["book_index"])

        if action == "borrow" and not books[book_index]["borrowed"]:
            books[book_index]["borrowed"] = True
            books[book_index]["borrowed_by"] = username

        elif action == "return" and books[book_index]["borrowed_by"] == username:
            books[book_index]["borrowed"] = False
            books[book_index]["borrowed_by"] = ""

        save_books(books)

    return render_template("user_panel.html", books=books)

if __name__ == "__main__":
    app.run(debug=True)
