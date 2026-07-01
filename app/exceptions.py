# Import the base FastAPI exception class so we can build our custom versions from it
from fastapi import HTTPException, status

# --- CUSTOM BASE EXCEPTION ---
# This is our custom base class for any business logic failures in our store application
class FlashSaleException(HTTPException):
    # The default status code for business logic rule violations is 400 Bad Request
    status_code = status.HTTP_400_BAD_REQUEST
    # The default technical error code string that your future frontend can read instantly
    error_code = "BAD_REQUEST"
    # The human-readable default message to display if no specific details are provided
    detail = "A flash sale business rule violation occurred."

    # The initialization function that runs when you raise this error in your code
    def __init__(self, detail: str | None = None, error_code: str | None = None):
        # If a specific detail message was provided, use it; otherwise, use the default detail
        super().__init__(status_code=self.status_code, detail=detail or self.detail)
        # If a specific error code was provided, use it; otherwise, use the default error code
        if error_code:
            self.error_code = error_code


# --- SPECIFIC BUSINESS RULES EXCEPTIONS ---

# This exception runs when a user requests an item whose inventory stock has dropped to zero
class ProductOutOfStockException(FlashSaleException):
    # Set a highly descriptive technical error code string specifically for out of stock edge cases
    error_code = "PRODUCT_OUT_OF_STOCK"
    # Set a clear default message for clients or the frontend interface
    detail = "Sorry, this product is completely sold out!"


# This exception runs when a user attempts to buy more units than the shelf currently holds
class InsufficientStockException(FlashSaleException):
    # Set a descriptive error code string for partial stock shortages
    error_code = "INSUFFICIENT_STOCK"
    # Set the default message for instances where remaining units cannot fulfill the request
    detail = "Cannot fulfill order. Not enough items left in stock."


# This exception runs when an invalid identifier is passed into the product query search
class ProductNotFoundException(FlashSaleException):
    # Override the HTTP status code to a standard 404 Not Found response
    status_code = status.HTTP_404_NOT_FOUND
    # Set a descriptive error code string for empty query searches
    error_code = "PRODUCT_NOT_FOUND"
    # Set a clean default message indicating the product record does not exist
    detail = "The requested product was not found in our system."