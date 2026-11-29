import sqlite3


# db = sqlite3.connect('books-collection.db')
#
# cursor = db.cursor()

# cursor.execute("CREATE TABLE books (id INTEGER PRIMARY KEY, title varchar(250) NOT NULL UNIQUE,"
#                " author varchar(250) NOT NULL, rating FLOAT NOT NULL)")
#
# cursor.execute("INSERT INTO books VALUES(2, 'Secret Seven', 'Enid Blyton', '4.6')")
# db.commit()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///new-books-collection.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(80), unique=True, nullable=False)
    author = db.Column(db.String(120), unique=True, nullable=False)
    rating = db.Column(db.Float(), nullable=False)

    def __repr__(self):
        return f'<Book {self.title}>'


db.create_all()

# CREATING AN ENTRY IN THE DB
# book = Book(title="Secret Seven", author="Enid Blyton", rating=4.65)
# db.session.add(book)
# db.session.commit()

# READING RECORDS FROM DB
# all_books = db.session.query(Book).all()
#
# for books in all_books:
#     print(f"{books.id}\n{books.title}\n{books.author}")

# UPDATING RECORDS IN DB
# book_to_update = Book.query.filter_by(title="Harry Potter and The Deathly Hallows").first()
# book_to_update.title = "Harry Potter and the Goblet of Fire"
# db.session.commit()

# DELETING AN ENTRY FROM DB
# book_id = 2
# book_to_delete = Book.query.get(book_id)
# db.session.delete(book_to_delete)
# db.session.commit()