from sqlalchemy import create_engine, Column, Integer, String, DateTime, Date, Float, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker, scoped_session
from datetime import datetime

Base = declarative_base()

class Book(Base):
    __tablename__ = 'book'
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    author = Column(String(100), nullable=False)
    isbn = Column(String(20), unique=True, nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    available_quantity = Column(Integer, nullable=False, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Book {self.title}>'

class Member(Base):
    __tablename__ = 'member'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    phone = Column(String(20))
    membership_date = Column(Date, default=datetime.utcnow().date)
    role = Column(String(20), default='member')  # 'librarian' or 'member'

    def __repr__(self):
        return f'<Member {self.name}>'

class Borrow(Base):
    __tablename__ = 'borrow'
    id = Column(Integer, primary_key=True)
    book_id = Column(Integer, ForeignKey('book.id'), nullable=False)
    member_id = Column(Integer, ForeignKey('member.id'), nullable=False)
    borrow_date = Column(DateTime, default=datetime.utcnow)
    return_date = Column(DateTime, nullable=True)
    due_date = Column(DateTime, nullable=False)
    fine = Column(Float, default=0.0)

    book = relationship('Book', backref='borrows')
    member = relationship('Member', backref='borrows')

    def __repr__(self):
        return f'<Borrow {self.book.title} by {self.member.name}>'

# Database setup
engine = create_engine('sqlite:///library.db')
Base.metadata.create_all(engine)
session_factory = sessionmaker(bind=engine)
session = scoped_session(session_factory)

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    isbn = db.Column(db.String(20), unique=True, nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=1)
    available_quantity = db.Column(db.Integer, nullable=False, default=1)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Book {self.title}>'

class Member(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20))
    membership_date = db.Column(db.Date, default=datetime.utcnow().date)
    role = db.Column(db.String(20), default='member')  # 'librarian' or 'member'

    def __repr__(self):
        return f'<Member {self.name}>'

class Borrow(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    member_id = db.Column(db.Integer, db.ForeignKey('member.id'), nullable=False)
    borrow_date = db.Column(db.DateTime, default=datetime.utcnow)
    return_date = db.Column(db.DateTime, nullable=True)
    due_date = db.Column(db.DateTime, nullable=False)
    fine = db.Column(db.Float, default=0.0)

    book = db.relationship('Book', backref=db.backref('borrows', lazy=True))
    member = db.relationship('Member', backref=db.backref('borrows', lazy=True))

    def __repr__(self):
        return f'<Borrow {self.book.title} by {self.member.name}>'
