import requests
import threading

BASE_URL = "http://127.0.0.1:8000"

# Get document
response = requests.get(f"{BASE_URL}/document")

doc = response.json()

print("Initial Document:")
print(doc)

# -----------------------------
# USER A
# -----------------------------
def user_a():

    response = requests.put(
        f"{BASE_URL}/document",
        json={
            "content": "Updated by User A",
            "version": doc["version"]
        }
    )

    print("\nUser A Response:")
    print(response.status_code)
    print(response.json())

# -----------------------------
# USER B
# -----------------------------
def user_b():

    response = requests.put(
        f"{BASE_URL}/document",
        json={
            "content": "Updated by User B",
            "version": doc["version"]
        }
    )

    print("\nUser B Response:")
    print(response.status_code)
    print(response.json())

# Create threads
thread1 = threading.Thread(target=user_a)
thread2 = threading.Thread(target=user_b)

# Start both users simultaneously
thread1.start()
thread2.start()

thread1.join()
thread2.join()