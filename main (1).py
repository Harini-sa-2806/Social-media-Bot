from browser_setup import get_browser
from login import login_twitter
from post_creator import post_content
from scheduler import wait_before_post

USERNAME = "demo_user"
PASSWORD = "demo_password"

def main():
    driver = get_browser()
    login_twitter(driver, USERNAME, PASSWORD)
    wait_before_post(3)
    post_content(driver)
    driver.quit()

if __name__ == "__main__":
    main()
