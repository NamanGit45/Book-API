class AppError(Exception):
    status_code = 500
    code = "internal_error"
    headers = None
    
    def  __init__(self, message: str):
        super().__init__(message)
        self.message = message

class BookNotFound(AppError):
    status_code = 404
    code = "book_not_found"
    
    def __init__(self, book_id: int):
        message = f"Book with ID {book_id} not found."
        super().__init__(message)

class DuplicateBook(AppError):
    status_code = 409
    code = "duplicate_book"
    
    def __init__(self):
        message = "A book with the same title and author already exists."
        super().__init__(message)    

class UserNotFound(AppError):
    status_code = 404
    code = "user_not_found"

    def __init__(self, user_id: int):
        super().__init__(f"User {user_id} not found")


class DuplicateEmail(AppError):
    status_code = 409
    code = "duplicate_email"

    def __init__(self):
        super().__init__("Email already registered")


class InvalidCredentials(AppError):
    status_code = 401
    code = "invalid_credentials"
    headers = {"WWW-Authenticate": "Bearer"}

    def __init__(self):
        super().__init__("Incorrect email or password")


class InvalidToken(AppError):
    status_code = 401
    code = "invalid_token"
    headers = {"WWW-Authenticate": "Bearer"}

    def __init__(self):
        super().__init__("Invalid or expired token")
