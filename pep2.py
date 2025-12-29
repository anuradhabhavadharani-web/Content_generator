content_database = {
    "nlp": """Natural Language Processing (NLP) is a branch of Artificial Intelligence
that focuses on the interaction between computers and human language.
It helps machines understand, interpret, and generate human language.
Common applications include chatbots, sentiment analysis, and translation.""",

    "machine learning": """Machine Learning is a subset of Artificial Intelligence
that allows systems to learn from data without being explicitly programmed.
It uses algorithms to identify patterns and make predictions.
Examples include recommendation systems and spam detection.""",

    "artificial intelligence": """Artificial Intelligence (AI) refers to the simulation
of human intelligence in machines. These systems can perform tasks such as
problem solving, learning, and decision making.
AI is widely used in healthcare, finance, and robotics.""",

    "data science": """Data Science is the field that combines statistics, programming,
and domain knowledge to extract meaningful insights from data.
It involves data cleaning, analysis, and visualization.
Python and R are commonly used tools in data science."""
}

print("📘 Topic-Based Content Generator")
print("Available topics:")
for topic in content_database:
    print("-", topic.title())

print("\nType 'exit' to quit\n")

while True:
    user_topic = input("Enter a topic: ").lower()

    if user_topic == "exit":
        print("Program ended.")
        break

    if user_topic in content_database:
        print("\n📄 Content:\n")
        print(content_database[user_topic])
        print("\n" + "-"*50 + "\n")
    else:
        print("\n❌ Topic not found. Please choose from the available topics.\n")
