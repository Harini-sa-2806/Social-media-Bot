import time

def login_twitter(driver, username, password):
    driver.get("https://twitter.com/login")
    time.sleep(5)

    print("Opened Twitter login page")
    print(f"Simulating username entry: {username}")
    time.sleep(2)

    print("Simulating password entry")
    time.sleep(2)

    print("Login simulated successfully (RPA Demo Mode)")
