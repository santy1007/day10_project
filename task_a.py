import random
import datetime
import time
print("calling LLM...")
time.sleep(2)
print("got reply")
date = datetime.date.today()
print(f"Current date: {date}")
my_list = ["claude", "gemini", "chatgpt","llama","qwen"]
selected = random.choice(my_list)
random.shuffle(my_list)
print(f"Model of the day: {selected}")
print(my_list)