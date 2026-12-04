name = "Ana"
print(f"Hi {name}")
print("Hi {name}")
lang = "Python"
print(lang[0])
print(lang[-1])
print(len(lang))
print(lang[0:3])
print(lang[::-1])
try:
    lang[6]
except IndexError as e:
    print("IndexError:", e)
try:
    lang[0] = "J"
except TypeError as e:
    print("TypeError:", e)
lang.upper()
print(lang)
lang = lang.upper()
print(lang)
email = "  Ana@Mail.com \n"
clean = email.strip().lower()
print(clean)
print("a,b,c".split(","))
parts = "a,b,c".split(",")
print("-".join(parts))
print("@" in clean)
print("ANA" in clean)
