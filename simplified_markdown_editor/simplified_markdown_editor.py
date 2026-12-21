from pathlib import Path

formatters = [
    "plain", "bold", "italic", "header", "link",
    "inline-code", "ordered-list", "unordered-list", "new-line"
]

markdown = ""


def print_help():
    print("Available formatters:", " ".join(formatters))
    print("Special commands: !help !done")


while True:
    formatter = input("Choose a formatter: ")

    if formatter == "!help":
        print_help()

    elif formatter == "!done":
        output_file = Path(__file__).with_name("output.md")
        output_file.write_text(markdown, encoding="utf-8")
        break

    elif formatter not in formatters:
        print("Unknown formatting type or command")

    elif formatter == "new-line":
        markdown += "\n"

    elif formatter == "header":
        level = int(input("Level: "))
        if level < 1 or level > 6:
            print("The level should be within the range of 1 to 6.")
            continue

        text = input("Text: ")
        markdown += "#" * level + " " + text + "\n"

    elif formatter == "link":
        label = input("Label: ")
        url = input("URL: ")
        markdown += f"[{label}]({url})\n"

    elif formatter == "ordered-list" or formatter == "unordered-list":
        while True:
            try:
                rows = int(input("Number of rows: "))
                if rows <= 0:
                    print("The number of rows should be greater than zero")
                    continue
                break
            except ValueError:
                print("The number of rows should be greater than zero")

        for i in range(rows):
            text = input(f"Row #{i + 1}: ")

            if formatter == "ordered-list":
                markdown += f"{i + 1}. {text}\n"
            else:
                markdown += f"* {text}\n"

    else:
        text = input("Text: ")

        if formatter == "plain":
            markdown += text + "\n"
        elif formatter == "bold":
            markdown += "" + text + "\n"
        elif formatter == "italic":
            markdown += "*" + text + "*\n"
        elif formatter == "inline-code":
            markdown += "" + text + "\n"

    print(markdown)