# Python Crash Course for Developers — Part 1: Variables and types
Reel: Python-Crash-Course-Part-1_Variables-and-Types.mp4 (1:44, 1080x1920, Kokoro am_michael) · Cover: Cover_Python-Crash-Course-Part-1_1080x1920.png
Code (tested with Python 3.13): part-01_variables.py

## Script (spoken)
Python Crash Course for Developers, part one. Variables and types. Four basic types, and three traps that catch every beginner.

A variable is just a name that points to a value. No let, no var, no type declaration. name equals Ana, and you're done. Names are case sensitive, and Python uses snake case, like is admin.

The four basic types. int is a whole number, like twenty-nine. float is a decimal, like nineteen point nine nine. s t r is text, inside quotes. And bool is true or false, with a capital t and f.

Python checks types at runtime. type of age prints class int. Now reassign age equals twenty-nine in quotes, and Python doesn't complain. It's a string now. That's dynamic typing. Flexible, but it's how bugs sneak in.

Trap one. input and files always give you strings. So string five plus string five is fifty-five, not ten. Convert first. int of five plus five is ten.

Trap two. Division. seven slash two is three point five, because a single slash always returns a float. Need a whole number? Use double slash. seven double slash two is three.

Trap three. zero point one plus zero point two is not exactly zero point three. Floats are stored in binary, so you get zero point three, plus a tiny error. Use round for display, and the decimal module for money.

And none means no value at all. Check it with is none, not double equals.

That's part one. Run every line yourself, then save this. Next part, strings.

Follow us for more learning, every single day.

## Code shown
```python
name = "Ana"
is_admin = False
age = 29
print(type(age))          # <class 'int'>
age = "29"
print(type(age))          # <class 'str'>
print("5" + "5")          # 55
print(int("5") + 5)       # 10
print(7 / 2)              # 3.5
print(7 // 2)             # 3
print(0.1 + 0.2)          # 0.30000000000000004
print(round(0.1 + 0.2, 2))  # 0.3
from decimal import Decimal
print(Decimal("0.1") + Decimal("0.2"))  # 0.3
result = None
if result is None:
    print("no value yet")
```

## Instagram caption
Python Crash Course for Developers — Part 1: Variables & Types 🐍

A variable is just a name pointing at a value. 4 basic types: int, float, str, bool (True/False with a capital letter).

3 traps every beginner hits:
1️⃣ "5" + "5" is "55" — input() and files give you strings, convert with int() first
2️⃣ 7 / 2 is 3.5 — single slash always returns a float, use // for 3
3️⃣ 0.1 + 0.2 is 0.30000000000000004 — use round() for display, Decimal for money
Bonus: check None with "is None", not ==

Run every line yourself and save this. Part 2: strings. Follow for a new part every day.

#python #learnpython #coding #programming #developers

## YouTube
Title: Python Crash Course Part 1: Variables and Types (3 Beginner Traps) #shorts
Description:
Python Crash Course for Developers, part 1. Variables, the 4 basic types (int, float, str, bool), dynamic typing, and the 3 traps that catch every beginner: string concatenation from input, float division vs floor division, and 0.1 + 0.2 floating point error. Plus how to check None the right way.

Code:
"5" + "5" gives 55, int("5") + 5 gives 10
7 / 2 gives 3.5, 7 // 2 gives 3
0.1 + 0.2 gives 0.30000000000000004, use round() or Decimal
if result is None

New part every day. Next: Python strings.
#python #learnpython #shorts
Tags: python, python tutorial, learn python, python for beginners, python crash course, python variables, python data types, int float str bool, python floor division, python float precision, python decimal, python none, coding, programming, rankcore ai
Settings: Shorts, category Education, not made for kids, language English, no paid promotion.

## TikTok caption
Python Crash Course Part 1: variables, types and 3 traps every beginner hits 🐍 "5"+"5" = 55, 7/2 = 3.5, 0.1+0.2 ≠ 0.3. Save it and run every line! #python #learnpython #coding #programming #techtok
Settings: allow comments, duet and stitch on; turn on the AI-generated content label (TTS voiceover).
