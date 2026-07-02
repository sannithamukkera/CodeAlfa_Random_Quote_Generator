import tkinter as tk
import random

quotes = [
    ("Believe in yourself.", "Unknown"),
    ("Stay hungry, stay foolish.", "Steve Jobs"),
    ("Success is not final.", "Winston Churchill"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("Never give up.", "Unknown")
]

def new_quote():
    quote, author = random.choice(quotes)
    quote_label.config(text=quote)
    author_label.config(text="- " + author)

root = tk.Tk()
root.title("Random Quote Generator")
root.geometry("500x300")

quote_label = tk.Label(root,text="",font=("Arial",16),wraplength=450)
quote_label.pack(pady=40)

author_label = tk.Label(root,font=("Arial",12))
author_label.pack()

tk.Button(root,text="New Quote",command=new_quote).pack(pady=20)

new_quote()

root.mainloop()