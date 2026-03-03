# 02_string_manipulation
# Exercise: Simple Text Analyzer

text = """Python is a powerful programming language. It's easy to learn
and versatile! You can use Python for web development, data science, and
automation. The syntax is clean and readable.
This makes Python perfect for beginners and experts alike."""

# Count characters
characters = len(text)

# Count words
words = len(text.split())

# Count sentences
sentences = text.count(".") + text.count("!") + text.count("?")

# Output
print("Characters:", characters)
print("Words:", words)
print("Sentences:", sentences)