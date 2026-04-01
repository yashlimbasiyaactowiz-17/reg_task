import re

message = "This is a string with 5 numbers 12345 in it."

print("5" in message)
print(message.find("5"))
print(message[22])

text = "Hello India"
result = re.search("India", text)
print(result.group())  # India  