import pandas as pd
import time

def post_content(driver):
    data = pd.read_csv("data/posts.csv")
    caption = data.iloc[0]["caption"]

    print("Preparing post content...")
    time.sleep(2)

    print("Post caption:")
    print(caption)

    time.sleep(2)
    print("Post published successfully (RPA Demo Mode)")
