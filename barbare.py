from flask import Flask, jsonify, request
import os
import json
app = Flask(__name__)
DATA_FILE = "books.json"
def load_books():
    if not os.path.exists(DATA_FILE):
     return []
    with open(DATA_FILE,"r",encoding="utf-8") as books:
     return json.load(books)
def save_book(new_book):
    with open(DATA_FILE,"w") as books:
        json.dump(new_book, books, ensure_ascii=False,encoding="utf-8",
                  indent=4)  # ensure_ascii=False allows for Georgian characters to be saved correctly,
                            # indent=4 makes the JSON file more readable
@app.route("/")
def home():
    return "ეს არის ჩვენი წიგნების საიტი"
@app.route("/books")
def all_books():
    books =load_books()
    if not books:
      return jsonify({"message":"წიგნები არ არსებობს"}),404
    return jsonify(books),200
@app.route("/add_book", methods=["POST"])
def add_book():
    data = request.get_json()
    books = load_books()
    new_book = {
        "title": data.get("title"),
        "author": data.get("author"),
        "rate":data.get("rate"),
        "status":data.get("status"),
        "genre":data.get("genre"),
        "fav_character":data.get("fav_character"),
        "id": len(books) + 1,
    }
    books.append(new_book)
    save_book(books)
    return jsonify({"book":new_book,"message": "წიგნი წარმატებით დაემატა"}),200
@app.route("/details/<int:book_id>")
def detailed_book(book_id):
    books =load_books()
    for book in books:
        if book["id"] == book_id:
              return jsonify(book),200
    return jsonify({"error":"წიგნი არ მოიძებნა"}), 404

@app.route("/delete/<int:book_id>",methods=["DELETE"])
def delete_book(book_id):
        books = load_books()
        found = False
        for book in books:
            if book["id"] == book_id:
                books.remove(book)
                found = True
                break
        if found:
          save_book(books)
        return jsonify({"comment": "წიგნი წარმატებით წაიშალა"})
@app.route("/edit_book/<int:book_id>", methods=["PUT"])
def edit_book(book_id):
    books = load_books()
    update_data = request.json

    for book in books:
        if book["id"] == book_id:
            book["title"] = update_data["title"]
            book["author"] = update_data["author"]
            save_book(books)

            return jsonify(book, {"message":"წიგნი წარმატებით დარედაქტირდა"}), 200
    return jsonify({"error": "თქვენს მიერ არჩეული წიგნი არ მოიძებნა"}), 404
app.run(debug=True)