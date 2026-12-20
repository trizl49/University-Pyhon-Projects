book = {
    "title": "The Hobbit",
    "author": "J. R. R. Tolkien",
    "pages": 310,
    "genre": "fantasy",
    "available": True
}

print("Title:", book["title"])
print("Author:", book["author"])
print("Pages:", book["pages"])
print("Genre:", book["genre"])

if book["available"]:
    print("Status: available")
else:
    print("Status: on loan")