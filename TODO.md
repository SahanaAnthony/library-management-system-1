 # Library Management System - TODO List

## Project Setup
- [x] Create requirements.txt with necessary dependencies (Flask, SQLAlchemy, Flask-WTF for forms)
- [x] Create models.py with SQLAlchemy models (Book, Member, Borrow)
- [x] Create app.py with Flask application setup, database initialization, and basic routes

## Database Models
- [ ] Define Book model (title, author, isbn, quantity, available_quantity)
- [ ] Define Member model (name, email, phone, membership_date, role)
- [ ] Define Borrow model (book_id, member_id, borrow_date, return_date, fine)

## Routes and Views
- [ ] Implement book management routes (list, add, edit, delete)
- [ ] Implement member management routes (list, add, edit, delete)
- [ ] Implement borrowing routes (borrow book, return book, calculate fine)
- [ ] Add basic authentication and role-based access (librarian, member)

## Templates and UI
- [x] Create templates/base.html with Bootstrap layout
- [x] Create templates/index.html (dashboard)
- [x] Create templates/books.html (book catalog)
- [x] Create templates/members.html (member list)
- [x] Create templates/borrow.html (borrowing interface)
- [x] Create static/css/style.css for custom styling

## Testing and Finalization
- [x] Test database relationships and CRUD operations
- [x] Test fine calculation logic
- [x] Run the app and verify all features work
- [x] Add any missing features or fixes based on testing
