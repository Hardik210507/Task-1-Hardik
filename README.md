# RuleBot - Rule-Based AI Chatbot

## Description

RuleBot is a simple rule-based chatbot created using Python. It responds to user messages based on predefined rules and keywords.

The chatbot can greet the user, answer basic questions, explain what AI is, tell its name, and end the conversation when the user types `bye`, `exit`, or `quit`.

This project is beginner-friendly and helps in understanding how a basic chatbot works without using machine learning or advanced AI models.

## Features

* Takes user input from the terminal
* Cleans user input by converting it to lowercase and removing extra spaces
* Responds to predefined questions and commands
* Uses random responses for some inputs
* Displays a default message when the input is not understood
* Supports exit commands like `bye`, `exit`, and `quit`
* Simple and beginner-friendly Python code

## Technologies Used

* Python
* Random module

## How It Works

1. The chatbot starts with a welcome message.
2. The user enters a message in the terminal.
3. The input is cleaned using the `clean_input()` function.
4. The cleaned input is checked against predefined responses.
5. If the input matches a command, the chatbot gives a suitable response.
6. If the input does not match any command, the chatbot asks the user to type `help`.
7. The chatbot stops when the user types `bye`, `exit`, or `quit`.

## Supported Commands

You can try typing the following commands:

```text
hello
hi
how are you
what is ai
what is your name
who created you
help
bye
exit
quit
```

## How to Run

### Step 1: Install Python

Make sure Python is installed on your computer.

You can check it by running:

```bash
python --version
```

### Step 2: Open the Project Folder

Open the folder where your `Task01.py` file is saved.

### Step 3: Run the Program

Run the following command in the terminal:

```bash
python Task01.py
```

### Step 4: Start Chatting

After running the file, the chatbot will start in the terminal. You can type commands like `hello`, `help`, or `what is ai`.

## Project Structure

```text
RuleBot/
│
├── Task01.py
└── README.md
```

## Future Improvements

* Add more questions and answers
* Make the chatbot understand similar sentences
* Add a graphical user interface
* Store chat history
* Add voice input and output
* Connect the chatbot with an AI API

## Author

Hardik Dandekar
