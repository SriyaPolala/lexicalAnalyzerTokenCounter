import re

KEYWORDS = {
    "int", "float", "if", "else", "for", "while",
    "return", "char", "double", "void"
}

OPERATORS = {
    "+", "-", "*", "/", "%", "=", "==", "!=", "<", ">"
}

SEPARATORS = {
    "(", ")", "{", "}", "[", "]", ";", ",", ":"
}


def lexical_analyzer(filename):

    tokens = []

    with open(filename, "r") as file:
        source = file.read()

    pattern = re.compile(
        r'//[^\n]*'
        r'|"(?:\\.|[^"\\])*"'
        r'|==|!=|<=|>=|\+\+|--'
        r'|[A-Za-z_][A-Za-z0-9_]*'
        r'|(?:\d+(?:\.\d*)?|\.\d+)'
        r'|[+\-*/%=<>!]'
        r'|[()\[\]{};,.:]'
        r'|.'
    )

    matches = pattern.findall(source)

    for token in matches:

        if token.isspace():
            continue

        if token.startswith("//"):
            tokens.append((token, "Comment"))

        elif token.startswith('"'):
            tokens.append((token, "String Literal"))

        elif token in KEYWORDS:
            tokens.append((token, "Keyword"))

        elif re.match(r'^[A-Za-z_][A-Za-z0-9_]*$', token):
            tokens.append((token, "Identifier"))

        elif re.match(r'^\d+(?:\.\d*)?$', token):
            tokens.append((token, "Constant"))

        elif token in OPERATORS:
            tokens.append((token, "Operator"))

        elif token in SEPARATORS:
            tokens.append((token, "Separator"))

        else:
            tokens.append((token, "Special Symbol"))

    return tokens


def display_tokens(tokens):

    print("\nTOKEN TYPE")
    print("-" * 50)

    for token, token_type in tokens:

        if token_type == "Comment":
            continue

        print(f"{token:<20} {token_type}")

    counts = {
        "Keyword": 0,
        "Identifier": 0,
        "Operator": 0,
        "Constant": 0,
        "String Literal": 0,
        "Separator": 0,
        "Special Symbol": 0,
        "Comment": 0
    }

    for _, token_type in tokens:
        counts[token_type] += 1

    print("\n" + "-" * 50)
    print("Token Count")

    print(f"Keywords        : {counts['Keyword']}")
    print(f"Identifiers     : {counts['Identifier']}")
    print(f"Operators       : {counts['Operator']}")
    print(f"Constants       : {counts['Constant']}")
    print(f"String Literals : {counts['String Literal']}")
    print(f"Separators      : {counts['Separator']}")
    print(f"Special Symbols : {counts['Special Symbol']}")
    print(f"Comments        : {counts['Comment']}")


if __name__ == "__main__":

    tokens = lexical_analyzer("sample_input.txt")
    display_tokens(tokens)
