from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary book storage
books = []

@app.route("/")
def home():
    search_query = request.args.get("search", "").strip()

    if search_query:
        filtered_books = [
            book for book in books
            if search_query.lower() in book["title"].lower()
        ]
    else:
        filtered_books = books

    return render_template(
        "index.html",
        books=filtered_books,
        search_query=search_query
    )

@app.route("/add", methods=["POST"])
def add_book():
    title = request.form.get("title")
    author = request.form.get("author")

    if title and author:
        book = {
            "id": len(books) + 1,
            "title": title,
            "author": author,
            "status": "Available"
        }
        books.append(book)

    return redirect(url_for("home"))


@app.route("/issue/<int:book_id>")
def issue_book(book_id):
    for book in books:
        if book["id"] == book_id and book["status"] == "Available":
            book["status"] = "Issued"
            break

    return redirect(url_for("home"))


@app.route("/return/<int:book_id>")
def return_book(book_id):
    for book in books:
        if book["id"] == book_id and book["status"] == "Issued":
            book["status"] = "Available"
            break

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
