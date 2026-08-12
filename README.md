# 🤖 Command-Based Simple AI Assistant

## Course Information

**Course Code:** 02UAML204
**Course Name:** Introduction to Artificial Intelligence

---

## 📌 Project Description

This project is a **Python-based Command-Based Simple AI Assistant** developed using an AI-assisted programming approach.

The assistant allows users to interact with the program using simple text commands instead of selecting options from a numbered menu.

The AI Assistant can:

* Recognize greetings
* Display the current date and time
* Perform basic arithmetic calculations
* Provide help instructions
* Handle invalid commands
* Handle division by zero
* Continue the conversation until the user enters `exit`

The project is designed as an educational example to understand the basic concepts involved in developing an AI-assisted application.

---

## 🎯 Project Objective

The main objective of this project is to understand how a simple command-based AI Assistant can be designed and implemented using Python.

The project demonstrates:

* Python function design
* User input processing
* Text command recognition
* Conditional statements
* Loops
* Arithmetic operations
* Error handling
* Input validation
* Debugging
* AI-assisted programming
* Software testing

GitHub Copilot Chat was used as a programming assistant during development. The generated suggestions were reviewed, modified, executed, and tested before being included in the final project.

---

## 🛠️ Technologies Used

| Technology              | Purpose                   |
| ----------------------- | ------------------------- |
| **Python**              | Main programming language |
| **GitHub Copilot Chat** | AI programming assistant  |
| **Visual Studio Code**  | Code editor               |
| **Git**                 | Version control           |
| **GitHub**              | Repository hosting        |

---

# ✨ Features

The Simple AI Assistant provides the following features:

1. 🤖 Greeting recognition
2. 👋 Supports `hello`, `hi`, and `hey`
3. 📅 Displays the current date
4. 🕐 Displays the current time
5. 🧮 Performs addition
6. ➖ Performs subtraction
7. ✖️ Performs multiplication
8. ➗ Performs division
9. ⚠️ Handles division by zero
10. 📖 Provides a help command
11. ❌ Handles unknown commands
12. 🔄 Supports continuous conversation
13. 🚪 Exits when the user enters `exit`

---

# 💬 Command-Based Interaction

The application does not use a traditional numbered menu.

Instead, the user directly enters commands.

### Example

```text
==================================================
              🤖 SIMPLE AI AGENT
==================================================
Hello! I am your Simple AI Agent. How can I help you?

You: hello

🤖 AI Agent:
Hello! I am your Simple AI Agent. How can I help you?

You: calculate 10+5

🤖 AI Agent:
Calculation Result = 15

You: time

🤖 AI Agent:
Current date and time is:
12-08-2026 02:20:35 PM

You: help

🤖 AI Agent:
Available commands:
hello
hi
hey
date
time
calculate
help
exit

You: exit

🤖 AI Agent:
Goodbye! Thank you for using the Simple AI Agent.
```

---

# 🧠 System Workflow

The basic workflow of the application is:

```text
                  START
                    |
                    v
          Display AI Agent Message
                    |
                    v
            Receive User Input
                    |
                    v
             Convert to Lowercase
                    |
                    v
             Analyze User Command
                    |
        +-----------+-----------+
        |           |           |
        v           v           v
     Greeting     Date/Time   Calculator
        |           |           |
        +-----------+-----------+
                    |
                    v
              Generate Response
                    |
                    v
             Display Response
                    |
                    v
            Is command "exit"?
               /         \
             No           Yes
             |             |
             v             v
       Receive New       Goodbye
          Input            |
                           v
                          END
```

The program continues accepting commands until the user enters `exit`.

---

# 🔧 Main Program Functions

The application is divided into separate functions to keep the program organized.

## `greet_user()`

This function generates the greeting message for the user.

Example:

```text
🤖 AI Agent:
Hello! I am your Simple AI Agent. How can I help you?
```

---

## `get_current_datetime()`

This function uses Python's `datetime` module to obtain the current system date and time.

Example:

```text
🤖 AI Agent:
Today's date and time is:
12-08-2026 02:20:35 PM
```

---

## `perform_arithmetic()`

This function performs basic mathematical operations.

Supported operations:

* Addition
* Subtraction
* Multiplication
* Division

Examples:

```text
add       → 10 + 5
subtract  → 10 - 5
multiply  → 10 * 5
divide    → 10 / 5
```

The function also checks for division by zero.

---

## `main()`

The `main()` function controls the complete interaction with the user.

It:

* Displays the AI Agent heading
* Displays the greeting
* Shows available options
* Receives user input
* Performs calculations
* Displays date and time
* Handles invalid commands
* Continues the interaction
* Terminates when the user selects `exit`

---

# 🧮 Calculator

The calculator supports four basic arithmetic operations.

### Addition

```text
Enter operation: add
Enter first number: 10
Enter second number: 20

🤖 AI Agent:
Calculation Result = 30
```

### Subtraction

```text
Enter operation: subtract
Enter first number: 20
Enter second number: 8

🤖 AI Agent:
Calculation Result = 12
```

### Multiplication

```text
Enter operation: multiply
Enter first number: 6
Enter second number: 7

🤖 AI Agent:
Calculation Result = 42
```

### Division

```text
Enter operation: divide
Enter first number: 50
Enter second number: 5

🤖 AI Agent:
Calculation Result = 10.0
```

---

# ⚠️ Error Handling

The application includes basic error handling.

## Division by Zero

If the user enters:

```text
Enter operation: divide
Enter first number: 20
Enter second number: 0
```

The application displays:

```text
🤖 AI Agent:
Calculation Result = Error: Cannot divide by zero.
```

The program continues running instead of terminating unexpectedly.

---

## Invalid Operation

If an unsupported operation is entered:

```text
Enter operation: square
```

The program displays:

```text
🤖 AI Agent:
Calculation Result = Invalid operation.
```

---

## Invalid Menu Choice

If an incorrect choice is entered:

```text
👉 Enter your choice: 7
```

The application displays:

```text
❌ Invalid choice!
Please select 1, 2, or 3.
```

---

# 📖 Help System

The application provides a simple help system through the menu and command descriptions.

The available features are:

```text
[1] Date and Time
[2] Calculator
[3] Exit
```

For the calculator, the supported operations are:

```text
add
subtract
multiply
divide
```

---

# ▶️ Running the Application

## 1. Open the Project

Open the project folder in **Visual Studio Code**.

## 2. Check Python Installation

Open the terminal and run:

```bash
python --version
```

If Python is installed correctly, the installed Python version will be displayed.

## 3. Run the Program

If the Python file is named `agent.py`, run:

```bash
python agent.py
```

## 4. Start Using the Assistant

The terminal displays:

```text
==================================================
              🤖 SIMPLE AI AGENT
==================================================
Hello! I am your Simple AI Agent. How can I help you?
```

The user can then interact with the application.

---

# 📋 Available Commands / Operations

| Command / Operation | Purpose                            |
| ------------------- | ---------------------------------- |
| `hello`             | Displays a greeting                |
| `hi`                | Displays a greeting                |
| `hey`               | Displays a greeting                |
| `date`              | Displays the current date          |
| `time`              | Displays the current date and time |
| `add`               | Performs addition                  |
| `subtract`          | Performs subtraction               |
| `multiply`          | Performs multiplication            |
| `divide`            | Performs division                  |
| `help`              | Displays available instructions    |
| `exit`              | Terminates the program             |

---

# 📁 Project Structure

```text
Simple-AI-Agent/
│
├── agent.py
├── README.md
├── CONTRIBUTION.md
└── .gitignore
```

### `agent.py`

Contains the main Python implementation of the Simple AI Agent.

### `README.md`

Contains project documentation, features, installation instructions, commands, testing information, and project details.

### `CONTRIBUTION.md`

Contains the AI contribution log and explains how GitHub Copilot Chat was used during development.

### `.gitignore`

Contains files and folders that should not be uploaded to the GitHub repository.

---

# 🤖 AI-Assisted Development

**GitHub Copilot Chat** was used as an AI programming assistant during the development of this project.

It helped with:

* Designing the program structure
* Creating Python functions
* Suggesting conditional statements
* Implementing date and time functionality
* Developing arithmetic operations
* Handling division by zero
* Improving user input handling
* Debugging errors
* Improving console output
* Reviewing the final implementation

The AI-generated suggestions were not used blindly.

The code was reviewed, modified, executed, tested, and verified before being used in the final project.

---

# 👨‍💻 Developer Contribution

My contribution to the project included:

* Selecting the project idea
* Designing the Simple AI Agent
* Choosing the required features
* Deciding the interaction style
* Reviewing AI-generated suggestions
* Modifying the Python implementation
* Testing different inputs
* Testing arithmetic operations
* Testing date and time functionality
* Testing division by zero
* Testing invalid operations
* Checking the final console output
* Debugging program errors
* Preparing the README documentation
* Preparing the AI contribution log
* Verifying the final application

---

# 🧪 Testing

The application was tested using both valid and invalid inputs.

| Test Case         | Input              | Expected Result                 | Status   |
| ----------------- | ------------------ | ------------------------------- | -------- |
| Greeting          | `hello`            | Greeting displayed              | ✅ Passed |
| Greeting          | `hi`               | Greeting displayed              | ✅ Passed |
| Greeting          | `hey`              | Greeting displayed              | ✅ Passed |
| Date/Time         | `1`                | Current date and time displayed | ✅ Passed |
| Addition          | `add: 10 + 5`      | `15` returned                   | ✅ Passed |
| Subtraction       | `subtract: 20 - 8` | `12` returned                   | ✅ Passed |
| Multiplication    | `multiply: 6 × 7`  | `42` returned                   | ✅ Passed |
| Division          | `divide: 50 / 5`   | `10` returned                   | ✅ Passed |
| Division by Zero  | `20 / 0`           | Error message                   | ✅ Passed |
| Invalid Operation | `square`           | Invalid operation message       | ✅ Passed |
| Invalid Choice    | `7`                | Invalid choice message          | ✅ Passed |
| Exit              | `3`                | Program terminates              | ✅ Passed |

---

# 🐍 Python Concepts Used

The project helped demonstrate the following Python concepts:

* Functions
* Function parameters
* Return values
* Variables
* Strings
* String methods
* Conditional statements
* `if-elif-else`
* `while` loops
* User input
* Arithmetic operators
* Exception/error handling
* Modules
* `datetime`
* Input validation
* Debugging

---

# 🔄 Development Process

The project followed an iterative development approach:

```text
              Project Idea
                   ↓
          Identify Features
                   ↓
            Create AI Prompt
                   ↓
       Review Copilot Suggestion
                   ↓
           Write / Modify Code
                   ↓
             Run Program
                   ↓
            Test Features
                   ↓
          Find Errors/Problems
                   ↓
             Modify Code
                   ↓
                Retest
                   ↓
           Final Application
```

This process allowed AI assistance to be combined with manual development, testing, debugging, and decision-making.

---

# 🆚 Difference from Traditional Menu-Based Programs

A traditional application may require the user to select a numbered option:

```text
1. Greeting
2. Date and Time
3. Calculator
4. Exit
```

The modified application provides a more interactive AI Agent-style interface:

```text
🤖 SIMPLE AI AGENT

You: hello

🤖 AI Agent:
Hello! I am your Simple AI Agent. How can I help you?

You: calculate 10+5

🤖 AI Agent:
Calculation Result = 15
```

This makes the application easier to understand as a basic conversational assistant.

---

# ⚠️ Limitations

This is an educational Simple AI Agent and therefore has several limitations:

* It supports only predefined tasks.
* It does not use machine learning.
* It does not use a large language model.
* It does not connect to an external AI API.
* It cannot answer general knowledge questions.
* The calculator supports only basic arithmetic operations.
* It does not maintain long-term conversation memory.
* The command recognition is limited compared with advanced AI assistants.

These limitations are intentional because the main purpose of the project is to understand the basic development process of an AI-assisted Python application.

---

# 🚀 Future Improvements

The project can be improved in the future by adding:

* Natural-language command recognition
* More advanced mathematical calculations
* Weather information
* Unit conversion
* General question answering
* Conversation history
* Voice input
* Text-to-speech
* File handling
* Database integration
* API integration
* Real AI model integration
* Natural Language Processing (NLP)

---

# 📌 Conclusion

The **Command-Based Simple AI Assistant** is a basic Python application that demonstrates how users can interact with a program using simple commands.

The application provides greeting functionality, date and time information, arithmetic calculations, error handling, and continuous interaction.

The project also demonstrates the use of **GitHub Copilot Chat as an AI-assisted programming tool**. AI suggestions were reviewed and modified by the developer, followed by testing and debugging to verify the final implementation.

Overall, this project provided practical experience with Python programming, command processing, functions, loops, conditional statements, error handling, testing, debugging, and AI-assisted software development.
