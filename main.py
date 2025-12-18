import streamlit as st
from library import Library
from book import Book

# Initialize library in session state
if 'library' not in st.session_state:
    st.session_state.library = Library()

library = st.session_state.library

st.title("📚 Digital Library System")

menu = st.sidebar.selectbox("Choose an option", [
    "Add Book",
    "Update Book Copies",
    "Search by Title",
    "Search by Author",
    "Borrow Book",
    "Return Book",
    "View Borrowed Books",
    "View All Books"
])

if menu == "Add Book":
    st.header("Add a New Book")
    with st.form("add_book_form"):
        book_id = st.text_input("Book ID")
        title = st.text_input("Book Title")
        author = st.text_input("Author Name")
        total_copies = st.number_input("Total Copies", min_value=1, step=1)
        submitted = st.form_submit_button("Add Book")
        if submitted:
            available_copies = total_copies
            book = Book(book_id, title, author, total_copies, available_copies)
            library.add_book(book)
            st.success("Book added successfully!")

elif menu == "Update Book Copies":
    st.header("Update Book Copies")
    with st.form("update_copies_form"):
        book_id = st.text_input("Book ID")
        new_total_copies = st.number_input("New Total Copies", min_value=0, step=1)
        submitted = st.form_submit_button("Update Copies")
        if submitted:
            result = library.update_copies(book_id, new_total_copies)
            if "successfully" in result:
                st.success(result)
            else:
                st.error(result)

elif menu == "Search by Title":
    st.header("Search Book by Title")
    title = st.text_input("Enter Book Title")
    if st.button("Search"):
        result = library.search_by_title(title)
        st.write(result)

elif menu == "Search by Author":
    st.header("Search Book by Author")
    author = st.text_input("Enter Author Name")
    if st.button("Search"):
        result = library.search_by_author(author)
        st.write(result)

elif menu == "Borrow Book":
    st.header("Borrow a Book")
    with st.form("borrow_form"):
        user_id = st.text_input("Your User ID")
        name = st.text_input("Your Name")
        book_id = st.text_input("Book ID")
        submitted = st.form_submit_button("Borrow Book")
        if submitted:
            result = library.borrow_book(user_id, name, book_id)
            if "successfully" in result:
                st.success(result)
            else:
                st.error(result)

elif menu == "Return Book":
    st.header("Return a Book")
    with st.form("return_form"):
        user_id = st.text_input("Your User ID")
        book_id = st.text_input("Book ID")
        submitted = st.form_submit_button("Return Book")
        if submitted:
            result = library.return_book(user_id, book_id)
            if "successfully" in result:
                st.success(result)
            else:
                st.error(result)

elif menu == "View Borrowed Books":
    st.header("View Your Borrowed Books")
    user_id = st.text_input("Your User ID")
    if st.button("View"):
        result = library.view_borrowed_books(user_id)
        st.write(result)

elif menu == "View All Books":
    st.header("All Books in Library")
    result = library.view_all_books()
    st.text(result)