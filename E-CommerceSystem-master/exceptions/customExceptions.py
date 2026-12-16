
class ECommerceException(Exception):
    """Base exception for the e-commerce system."""
    pass


class UserNotFoundError(ECommerceException):
    pass


class ProductNotFoundError(ECommerceException):
    pass


class CategoryNotFoundError(ECommerceException):
    pass


class OrderNotFoundError(ECommerceException):
    pass


class InsufficientStockError(ECommerceException):
    pass


class InvalidCredentialsError(ECommerceException):
    pass


class AuthorizationError(ECommerceException):
    pass


class DuplicateEmailError(ECommerceException):
    pass


class DuplicateCategoryError(ECommerceException):
    pass


class EmptyCartError(ECommerceException):
    pass


class ValidationError(ECommerceException):
    pass
