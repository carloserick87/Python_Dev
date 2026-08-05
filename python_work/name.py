name="carlos erick"
print(name.title())
print(name.upper())
print(name.lower())

# Concatenating Strings
first_name="carlos"
last_name="mandujano"
full_name= first_name + " " +last_name
print("Hello, " + full_name + "!")

message ="Hello, " + full_name.title() + "!"
print(message)

# Strings with Tabs
languages="python\nJava\nC++"
programming="\tPython"
print(languages)
print(programming)

# Stripping Whitespace
favorite_language='python ' # Trailing whitespace
print(favorite_language.rstrip())
favorite_language=' python' # Leading whitespace
print(favorite_language.strip())
