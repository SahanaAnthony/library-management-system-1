from flask import Flask, render_template, request, redirect, url_for, flash
from models import session, Book, Member, Borrow
from datetime import datetime, timedelta
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

@app.route('/')
def index():
    books = session.query(Book).all()
    members = session.query(Member).all()
    borrows = session.query(Borrow).filter(Borrow.return_date == None).all()
    return render_template('index.html', books=books, members=members, borrows=borrows)

# Book routes
@app.route('/books')
def books():
    books = Book.query.all()
    return render_template('books.html', books=books)

@app.route('/books/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        isbn = request.form['isbn']
        quantity = int(request.form['quantity'])

        book = Book(title=title, author=author, isbn=isbn, quantity=quantity, available_quantity=quantity)
        session.add(book)
        session.commit()
        flash('Book added successfully!')
        return redirect(url_for('books'))
    return render_template('add_book.html')

@app.route('/books/edit/<int:id>', methods=['GET', 'POST'])
def edit_book(id):
    book = session.query(Book).get(id)
    if book is None:
        flash('Book not found!')
        return redirect(url_for('books'))
    if request.method == 'POST':
        book.title = request.form['title']
        book.author = request.form['author']
        book.isbn = request.form['isbn']
        book.quantity = int(request.form['quantity'])
        book.available_quantity = int(request.form['available_quantity'])
        session.commit()
        flash('Book updated successfully!')
        return redirect(url_for('books'))
    return render_template('edit_book.html', book=book)

@app.route('/books/delete/<int:id>')
def delete_book(id):
    book = Book.query.get_or_404(id)
    session.delete(book)
    session.commit()
    flash('Book deleted successfully!')
    return redirect(url_for('books'))

# Member routes
@app.route('/members')
def members():
    members = Member.query.all()
    return render_template('members.html', members=members)

@app.route('/members/add', methods=['GET', 'POST'])
def add_member():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        role = request.form['role']

        member = Member(name=name, email=email, phone=phone, role=role)
        session.add(member)
        session.commit()
        flash('Member added successfully!')
        return redirect(url_for('members'))
    return render_template('add_member.html')

@app.route('/members/edit/<int:id>', methods=['GET', 'POST'])
def edit_member(id):
    member = Member.query.get_or_404(id)
    if request.method == 'POST':
        member.name = request.form['name']
        member.email = request.form['email']
        member.phone = request.form['phone']
        member.role = request.form['role']
        session.commit()
        flash('Member updated successfully!')
        return redirect(url_for('members'))
    return render_template('edit_member.html', member=member)

@app.route('/members/delete/<int:id>')
def delete_member(id):
    member = Member.query.get_or_404(id)
    db.session.delete(member)
    db.session.commit()
    flash('Member deleted successfully!')
    return redirect(url_for('members'))

# Borrow routes
@app.route('/borrow', methods=['GET', 'POST'])
def borrow_book():
    if request.method == 'POST':
        book_id = int(request.form['book_id'])
        member_id = int(request.form['member_id'])

        book = Book.query.get_or_404(book_id)
        member = Member.query.get_or_404(member_id)

        if book.available_quantity > 0:
            borrow = Borrow(book_id=book_id, member_id=member_id, due_date=datetime.utcnow() + timedelta(days=14))
            book.available_quantity -= 1
            session.add(borrow)
            session.commit()
            flash('Book borrowed successfully!')
        else:
            flash('Book not available!')
        return redirect(url_for('index'))
    books = Book.query.filter(Book.available_quantity > 0).all()
    members = Member.query.all()
    return render_template('borrow.html', books=books, members=members)

@app.route('/return/<int:id>', methods=['GET', 'POST'])
def return_book(id):
    borrow = Borrow.query.get_or_404(id)
    if request.method == 'POST':
        borrow.return_date = datetime.utcnow()
        # Calculate fine if overdue
        if borrow.return_date > borrow.due_date:
            days_overdue = (borrow.return_date - borrow.due_date).days
            borrow.fine = days_overdue * 1.0  # $1 per day
        borrow.book.available_quantity += 1
        session.commit()
        flash('Book returned successfully!')
        return redirect(url_for('index'))
    return render_template('return_book.html', borrow=borrow)

if __name__ == '__main__':
    print("Starting Library Management System...")
    print("App will be available at: http://localhost:5000 or http://127.0.0.1:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)
