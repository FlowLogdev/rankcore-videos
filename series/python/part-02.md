# Python Crash Course for Developers — Part 2: Strings
Reel: Python-Crash-Course-Part-2_Strings.mp4 (1:50, 1080x1920, Kokoro am_michael) · Cover: Cover_Python-Crash-Course-Part-2_1080x1920.png
Code (tested with Python 3.13): part-02_strings.py

## Script (spoken)
Python Crash Course for Developers, part two. Strings. How to build them, slice them, clean them, and the one rule that confuses everyone.

Build text with an f-string. Put an f right before the quotes, then drop any variable or expression inside curly braces. So this prints hi Ana. Forget the f, and Python prints the braces literally.

Every character has a position, called an index, and it starts at zero. lang zero is p. Negative indexes count from the end, so lang minus one is n. len of lang is six. Ask for lang six and you get an index error.

Slicing grabs a piece. lang zero to three gives p y t. The start is included, the end is not. Leave a side empty to go to the edge, and lang colon colon minus one reverses the whole string.

Now the rule that confuses everyone. Strings are immutable. lang zero equals j throws a type error. And lang dot upper does not change lang. It returns a new string. So assign it. lang equals lang dot upper.

Cleaning user input. strip removes spaces and newlines from both ends. lower makes it lowercase, and replace swaps text. Chain them. email dot strip dot lower turns messy input into ana at mail dot com.

split breaks a string into a list. a b c, split on comma, gives three items. join goes the other way, and it's called on the separator, not the list. dash dot join parts gives a b c.

To check if text contains something, use the in keyword. at sign in clean is true. It's case sensitive, so capital ana in clean is false.

That's part two. Run every line yourself, then save this. Next part, lists.

Follow us for more learning, every single day.

## Code shown
```python
name = "Ana"
print(f"Hi {name}")       # Hi Ana
print("Hi {name}")        # Hi {name}  (forgot the f)
lang = "Python"
print(lang[0])            # P
print(lang[-1])           # n
print(len(lang))          # 6
lang[6]                   # IndexError: string index out of range
print(lang[0:3])          # Pyt  (end excluded)
print(lang[:3], lang[2:]) # Pyt thon
print(lang[::-1])         # nohtyP
lang[0] = "J"             # TypeError: 'str' object does not support item assignment
lang.upper()
print(lang)               # Python  (unchanged)
lang = lang.upper()       # PYTHON
email = "  Ana@Mail.com \n"
clean = email.strip().lower()
print(clean)              # ana@mail.com
print(clean.replace("mail", "web"))  # ana@web.com
parts = "a,b,c".split(",")
print(parts)              # ['a', 'b', 'c']
print("-".join(parts))    # a-b-c
print("@" in clean)       # True
print("ANA" in clean)     # False (case sensitive)
```

## Instagram caption
Python Crash Course for Developers — Part 2: Strings 🐍

✅ f-strings: f"Hi {name}" — forget the f and the braces print literally
✅ Indexing starts at 0, lang[-1] is the last character, lang[6] on "Python" is an IndexError
✅ Slicing: lang[0:3] is "Pyt" — start included, end excluded. lang[::-1] reverses it
⚠️ The big rule: strings are immutable. lang.upper() returns a NEW string — assign it: lang = lang.upper()
✅ Clean input: email.strip().lower()
✅ split turns a string into a list, "-".join(parts) goes back (called on the separator!)
✅ "@" in clean checks for a substring — case sensitive

Run every line yourself and save this. Part 3: lists. Follow for a new part every day.

#python #learnpython #coding #programming #developers

## YouTube
Title: Python Crash Course Part 2: Strings (f-strings, Slicing, Immutability) #shorts
Description:
Python Crash Course for Developers, part 2. Everything you need to work with strings: f-strings, indexing from 0 and negative indexes, len(), slicing with the end excluded, reversing with [::-1], why strings are immutable (and why lang.upper() alone does nothing), cleaning input with strip() and lower(), replace(), split() and join(), and checking for a substring with the in keyword.

Code:
f"Hi {name}" gives Hi Ana
lang[0] is P, lang[-1] is n, lang[0:3] is Pyt
lang[0] = "J" raises TypeError, use lang = lang.upper()
"a,b,c".split(",") then "-".join(parts) gives a-b-c
"@" in clean gives True

New part every day. Next: Python lists.
#python #learnpython #shorts
Tags: python, python tutorial, learn python, python for beginners, python crash course, python strings, python f-strings, python slicing, python string methods, python split join, python immutable strings, python strip lower, coding, programming, rankcore ai
Settings: Shorts, category Education, not made for kids, language English, no paid promotion.

## TikTok caption
Python Crash Course Part 2: strings 🐍 f-strings, slicing, split/join and the rule that trips everyone: strings are immutable, so lang.upper() alone changes nothing. Save it and run every line! #python #learnpython #coding #programming #techtok
Settings: allow comments, duet and stitch on; turn on the AI-generated content label (TTS voiceover).
