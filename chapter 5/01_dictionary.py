# Dictionary is a collection of key-value pairs. It is unordered, mutable(changeable) and indexed. It is written in curly brackets and key-value pairs are separated by comma. Key and value are separated by colon. Key should be unique and value can be anything.

marks = {
    "Umair": 100,
    "Uzair": 88,
    "Danyal": 92,
}

print(marks, type(marks)) # print dictionary and its type
print(marks["Danyal"]) # print value of key "Danyal"