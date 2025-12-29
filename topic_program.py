file_path = "content.txt"

with open(file_path, "r") as file:
    text = file.read()

print("Topic-Based Content Display")
print("Type 'exit' to quit\n")

while True:
    topic = input("Enter a topic: ")

    if topic.lower() == "exit":
        print("Program ended.")
        break

    if topic.lower() in text.lower():
        print("\nContent:\n")
        for line in text.split("\n"):
            if topic.lower() in line.lower():
                print(line)
        print("\n" + "-"*40 + "\n")
    else:
        print("\nTopic not found.\n")
