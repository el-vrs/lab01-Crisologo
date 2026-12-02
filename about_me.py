def ask_age():
    """Keep asking until the user enters a whole number."""
    while True:
        raw = input("How old are you? ").strip()
        if raw.isdigit():
            return int(raw)
        print("Please enter a whole number.")


name = input("What's your name? ").strip()
age = ask_age()
language = input("What's your favorite programming language? ").strip()

rows = [
    f"Name:     {name}",
    f"Age:      {age}",
    f"Favorite: {language}",
]
title = "ABOUT ME"
width = max(len(title), *(len(row) for row in rows)) + 4

print()
print(f"╔{'═' * width}╗")
print(f"║{title:^{width}}║")
print(f"╠{'═' * width}╣")
for row in rows:
    print(f"║  {row:<{width - 2}}║")
print(f"╚{'═' * width}╝")