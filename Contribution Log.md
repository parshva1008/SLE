# AI Contribution Log

**Course:** 02UAML204 - Introduction to Artificial Intelligence
**Project:** Simple AI Agent
**AI Tool Used:** GitHub Copilot Chat
**Programming Language:** Python

---

## Step 1 - Planned the Command-Based AI Agent

### Prompt Given to GitHub Copilot

> Help me create a simple Python AI agent that accepts text commands and performs basic tasks such as greeting the user, displaying the current date and time, performing calculations, showing help, and exiting the program.

### AI Contribution

* Suggested creating a command-based conversational agent.
* Recommended using separate functions for different tasks.
* Suggested using a central function to process user input.
* Recommended using a continuous loop for conversation.

### My Contribution

* Decided to create a text-based AI Agent instead of a numbered menu.
* Selected the features required for the project.
* Planned the overall structure and behavior of the agent.

---

## Step 2 - Created the Greeting Feature

### Prompt Given to GitHub Copilot

> Create a Python function that allows the AI Agent to recognize greetings such as hello, hi, and hey.

### AI Contribution

* Suggested converting user input to lowercase.
* Provided conditional logic for recognizing greetings.
* Suggested different responses for common greetings.

### My Contribution

* Selected the final greeting messages.
* Tested different greeting commands.
* Modified the response to make the AI Agent more friendly.

### Example Commands

```text
hello
hi
hey
```

### Example Output

```text
🤖 AI Agent: Hello! I am your Simple AI Agent. How can I help you?
```

---

## Step 3 - Added Date and Time Feature

### Prompt Given to GitHub Copilot

> Add a feature that detects when the user asks for the current date or time and displays the current system date and time.

### AI Contribution

* Suggested importing Python's `datetime` module.
* Provided logic for obtaining the current date and time.
* Suggested detecting keywords such as `date` and `time`.

### My Contribution

* Tested different date and time commands.
* Checked whether the displayed date and time were correct.
* Modified the output format to make it easier to read.

### Example Commands

```text
what is the date
what is the time
show date and time
```

### Example Output

```text
🤖 AI Agent:
Today's date and time is:
12-08-2026 02:20:35 PM
```

---

## Step 4 - Added Text-Based Calculator

### Prompt Given to GitHub Copilot

> Add a calculator feature where the user can type an expression such as calculate 25+10 or calculate 50/5.

### AI Contribution

* Suggested extracting the mathematical expression from the user's message.
* Provided logic for performing arithmetic calculations.
* Suggested supporting addition, subtraction, multiplication, and division.

### My Contribution

* Selected the calculator commands.
* Tested different mathematical expressions.
* Manually verified the calculated results.
* Added understandable calculator output.

### Example Commands

```text
calculate 25+10
calculate 50-20
calculate 10*5
calculate 50/5
```

### Example Output

```text
🤖 AI Agent:
Calculation Result = 35
```

---

## Step 5 - Added Error Handling

### Prompt Given to GitHub Copilot

> Make the calculator safe by handling invalid expressions, incorrect input, and division by zero.

### AI Contribution

* Suggested using `try-except` for handling errors.
* Added a check for division by zero.
* Suggested displaying simple error messages instead of crashing the program.

### My Contribution

* Tested division by zero.
* Entered invalid mathematical expressions.
* Tested incorrect user input.
* Verified that the program continued running after an error.

### Example Output

```text
🤖 AI Agent:
Error: Cannot divide by zero.
```

---

## Step 6 - Added Help Command

### Prompt Given to GitHub Copilot

> Add a help command that displays all the commands supported by the Simple AI Agent.

### AI Contribution

* Suggested creating a help function.
* Generated a list of supported commands.
* Recommended keeping the instructions simple and clear.

### My Contribution

* Decided which commands should be displayed.
* Modified the help output.
* Tested the help command.

### Example Output

```text
🤖 SIMPLE AI AGENT - HELP

Available commands:

hello / hi / hey
date
time
calculate 25+10
help
exit
```

---

## Step 7 - Implemented Command Processing

### Prompt Given to GitHub Copilot

> Create a function that reads the user's text and identifies which command or feature should respond.

### AI Contribution

* Suggested creating a `process_input()` function.
* Generated conditional statements for identifying commands.
* Connected user commands with the appropriate functions.

### My Contribution

* Selected the keywords recognized by the AI Agent.
* Tested different forms of user input.
* Corrected commands that were not recognized correctly.
* Improved the responses of the agent.

---

## Step 8 - Added Continuous Conversation

### Prompt Given to GitHub Copilot

> Make the Simple AI Agent continue accepting user commands until the user enters exit.

### AI Contribution

* Suggested using a `while` loop.
* Added an exit condition.
* Connected the user input with the command-processing function.

### My Contribution

* Tested multiple commands in a single session.
* Tested the `exit` command.
* Verified that the agent continued working after every command.
* Checked that the program terminated correctly.

### Example

```text
You: hello
🤖 AI Agent: Hello! I am your Simple AI Agent. How can I help you?

You: calculate 20+30
🤖 AI Agent: Calculation Result = 50

You: what is the time
🤖 AI Agent: Current time is 02:20 PM

You: help
🤖 AI Agent: Here are the available commands...

You: exit
🤖 AI Agent: Goodbye! Thank you for using the Simple AI Agent.
```

---

## Step 9 - Improved the User Interface

### Prompt Given to GitHub Copilot

> Improve the console output of the Simple AI Agent so that it looks clean, professional, and easy to understand.

### AI Contribution

* Suggested adding headings and separators.
* Suggested using clear AI Agent response labels.
* Recommended improving the formatting of date, time, and calculator results.

### My Contribution

* Changed the console output design.
* Added the `🤖 AI Agent` label.
* Improved the readability of the responses.
* Tested the final appearance of the application.

---

## Step 10 - Final Testing and Debugging

### Prompt Given to GitHub Copilot

> Review the complete Simple AI Agent and identify possible syntax, logical, input, and runtime errors.

### AI Contribution

* Reviewed the Python implementation.
* Identified possible input-handling problems.
* Suggested improvements to command recognition.
* Suggested better error messages.
* Helped identify syntax and logical issues.

### My Contribution

* Tested greeting commands.
* Tested date and time commands.
* Tested calculator operations.
* Tested invalid calculations.
* Tested division by zero.
* Tested the help command.
* Tested invalid commands.
* Tested the exit command.
* Fixed minor formatting and logical problems.
* Verified the final working application.

---

# Overall AI Contribution

GitHub Copilot Chat was used as a development assistant throughout the project. It helped with Python syntax, function design, command processing, date and time handling, calculator logic, error handling, debugging, and improving the console output.

The AI provided suggestions and code examples, which were reviewed, modified, tested, and integrated into the final application.

# Overall My Contribution

I designed the overall concept of the Simple AI Agent and decided the features and commands that the application should support. I reviewed the AI-generated suggestions, modified the code and output, tested different inputs, identified errors, and verified the final behavior of the application.

I was responsible for selecting the final implementation, testing the application, and making the required changes to meet the project requirements.

# Final Project Features

The completed Simple AI Agent supports:

* Greeting the user.
* Understanding basic text commands.
* Displaying the current date.
* Displaying the current time.
* Performing addition.
* Performing subtraction.
* Performing multiplication.
* Performing division.
* Handling division by zero.
* Handling invalid commands.
* Providing a help command.
* Maintaining continuous conversation until the user enters `exit`.
* Providing clean and user-friendly console output.
