# 1
def title_except_small(text):
    small = {"va", "yoki", "ham", "bilan"}
    words = text.split()
    return " ".join(w.capitalize() if w not in small else w for w in words)

# 2
import re
def nested_parentheses(text):
    return re.findall(r"\(([^()]+)\)", text)

# 3
def strong_email(email):
    return "@" in email and email.count("@") == 1 and "." in email.split("@")[1]

# 4
def remove_duplicate_words(text):
    seen = set()
    result = []
    for w in text.split():
        if w not in seen:
            seen.add(w)
            result.append(w)
    return " ".join(result)

# 5
def palindrome_sentence(text):
    s = "".join(ch.lower() for ch in text if ch.isalnum())
    return s == s[::-1]
