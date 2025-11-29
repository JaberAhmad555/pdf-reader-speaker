import pyttsx3
import PyPDF2
from tkinter.filedialog import askopenfilename 

book = askopenfilename()

if book:
    pdfreader = PyPDF2.PdfReader(book)
    pages = len(pdfreader.pages)
    player = pyttsx3.init()
    print(f"Reading {pages} pages...")
    for i in range(pages):
        page = pdfreader.pages[i]
        text = page.extract_text()
        if text:
            clean_text = text.strip().replace('\n', ' ')
            print(f"Reading page {i+1}")
            player.say(clean_text)
            player.runAndWait()
else:
    print("No file selected.")