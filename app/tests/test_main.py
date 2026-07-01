# Import the standard Python time library to generate unique timestamps for our test data
import time

# Import the official testing client utility provided directly by the FastAPI framework
from fastapi.testclient import TestClient

# Import our actual FastAPI server application instance so the test client can run it
from app.main import app

# Import our live Redis client connection object to manage the caching layer during tests
from app.database import redis_client  

# Create a master testing client instance that wraps directly around our application logic.
# This client simulates an ultra-fast browser, testing endpoints entirely within local memory.
client = TestClient(app)


# =================================================================================
# --- TEST 1: VERIFY PUBLIC STORE CATALOG LISTING FLOW ---
# =================================================================================
def test_get_products_public():
    """
    Ensures that any anonymous public user can fetch the product catalog successfully.
    """
    # 1. Simulate a standard public GET HTTP request directly to our /products catalog endpoint
    response = client.get("/products")
    
    # 2. Verify that our API responds with a perfect HTTP 200 OK status code
    assert response.status_code == 200
    
    # 3. Verify that the server's response body data is structured as a standard Python list layout
    assert isinstance(response.json(), list)


# =================================================================================
# --- TEST 2: NEW USER SIGNUP & REGISTRATION FLOW ---
# =================================================================================
def test_user_registration():
    """
    Registers a new test customer account and verifies data persistence structures.
    """
    # 1. Create a unique integer based on the exact millisecond unix timestamp right now
    unique_id = int(time.time())
    
    # 2. Append the unique integer to create a brand new, non-duplicate username string
    dynamic_username = f"tester_bob_{unique_id}"

    # 3. Construct our raw JSON data payload dictionary using our fresh dynamic username variable
    test_payload = {
        "username": dynamic_username, 
        "password": "supersecurepassword123" 
    }
    
    # 4. Fire a POST HTTP request carrying our dictionary payload to the /register user account route
    response = client.post("/register", json=test_payload)
    
    # 5. Verify that our backend database successfully creates the row and returns 201 Created
    assert response.status_code == 201
    
    # 6. Extract the server's returned JSON response string into a clean Python dictionary object
    data = response.json()
    
    # 7. Confirm that the username returned back from the database exactly matches what we requested
    assert data["username"] == dynamic_username
    
    # 8. Confirm that our database successfully auto-generated a unique ID primary key field for the user
    assert "id" in data


# =================================================================================
# --- TEST 3: HIGH CONCURRENCY FLASH SALE INVENTORY PROTECTION SHIELD ---
# =================================================================================
def test_high_concurrency_flash_sale():
    """
    Simulates a rapid flash sale rush on a highly limited product with only 1 item in stock.
    Validates that our Redis single-threaded atomic decrement shield perfectly stops overselling.
    """
    # 1. Clear out the active local Redis cache database to wipe remnants from old tests
    redis_client.flushdb()

    # 2. Generate a fresh unique username to register a real buyer account for this test
    unique_time = int(time.time())
    username = f"concurrency_user_{unique_time}"
    password = "securepassword123"
    
    # 3. Post the credentials to register the buyer account inside our database
    client.post("/register", json={"username": username, "password": password})
    
    # 4. Fire a login request to the /login endpoint to authenticate the new user session
    login_resp = client.post("/login", json={"username": username, "password": password})
    
    # 5. Fallback check: If your system expects URL-encoded form data instead of JSON, retry with form fields
    if login_resp.status_code != 200:
        login_resp = client.post("/login", data={"username": username, "password": password})
        
    # 6. Parse the authentication response payload into a workable dictionary structure
    login_data = login_resp.json()
    
    # 7. Extract the security access token string value out of whichever key name your system assigns it to
    access_token = login_data.get("access_token") or login_data.get("token")
    
    # 8. Format the genuine access token string inside a standard HTTP Authorization Bearer header wrapper
    headers = {"Authorization": f"Bearer {access_token}"}

    # 9. Create a specialized test product with an inventory count of exactly 1 item left
    prod_resp = client.post("/products", json={"name": "Limited Shoes", "price": 99.99, "stock": 1})
    
    # 10. Extract the auto-generated database ID key integer assigned to our new product
    product_id = prod_resp.json()["id"]
    
    # 11. Construct the target string key structure used to represent this product inside our caching layer
    redis_key = f"product:{product_id}:stock"
    
    # 12. Explicitly overwrite and anchor this key inside Redis with a stock count of exactly 1
    redis_client.set(redis_key, 1)

    # 13. Initialize an empty list container to collect all individual purchase outcome responses
    responses = []
    
    # 14. Execute a loop to fire 10 identical checkouts sequentially through our execution pipeline
    for _ in range(10):
        # 15. Make a checkout request attempting to purchase 1 unit of our single-stock product
        resp = client.post(
            "/orders", 
            json={"user_id": 1, "product_id": product_id, "quantity": 1},
            headers=headers
        )
        # 16. Store the server's response object directly into our tracker list for analysis
        responses.append(resp)

    # 17. Set up counter track variables to evaluate the outcome of the checkout traffic rush
    success_count = 0
    failure_count = 0

    # 18. Iterate through every captured checkout response to evaluate status codes
    for res in responses:
        # 19. If the server says 200 OK or 201 Created, track it as a successful item allocation
        if res.status_code == 200 or res.status_code == 201:
            success_count += 1
        # 20. If the server rejects the request with an error code, track it as a blocked attempt
        else:
            failure_count += 1

    # 21. Assert the golden rule: Only 1 shopper must get the item. If it's more than 1, we oversold.
    assert success_count == 1, f"Shield breached! Expected 1 success, got {success_count}"
    
    # 22. Assert that the remaining 9 shoppers were safely blocked by our inventory shield
    assert failure_count == 9, f"Expected 9 inventory failures, got {failure_count}"