CodeSnip: A Command-Line Snippet Manager

Video Demo:  <https://youtu.be/IZLGnl6GF7Y>

Description:

This project is an interactive command-line tool written in Python, created as the final project for Harvard's CS50P, "Introduction to Programming with Python." The application provides a simple, fast, and persistent way for a developer to store, retrieve, list, and delete code snippets directly from their terminal.

The primary motivation for this project was to build a tool that I would personally use. As a programmer, I often find myself searching for the same small pieces of code (like reading a file, a list comprehension template, or a complex API call). This tool solves that problem by creating a personal, searchable library of snippets, saving time and reducing the need to search through old projects or the web.

Snippets are saved to a snippets.json file, making them persistent between uses. A key feature is the integration with the system clipboard; when a user "gets" a snippet, it is automatically copied for immediate pasting, making the workflow of using a snippet seamless.

How to Use

The program runs as a persistent interactive session.

Clone the repository:

git clone <your_repo_url>
cd <your_repo_folder>


Install dependencies:
This project requires one external library, pyperclip, for clipboard integration.

pip install -r requirements.txt


Run the program:
To start the application, simply run:

python project.py


Use the Interactive Menu:
Once running, you will see a menu of options. Type a command (e.g., add) and press Enter. The program will then prompt you for any required information.

add: Prompts you to enter a language, a name, and the code for a new snippet.

get: Prompts for a language and name, then shows the saved code on screen and copies it to your clipboard.

del: Prompts for a language and name, then deletes the snippet.

search: Prompts for a search term and shows any snippets whose names match.

list: Prompts for a language. If you press Enter, it lists the names of all snippets (so you know what to get). If you type a language (e.g., python), it filters for just that language.

exit: Quits the program.

Project Structure & Function Explanations

This project is split into the following files, as required by the CS50P specification.

project.py: This is the main application file, containing all core logic.

main(): This function is the entry point. It runs a while True loop to create an interactive menu, getting user input and calling the appropriate helper functions. It handles all user I/O (print and input).

load_snippets(filepath): This function loads the snippets.json file. It includes error handling for FileNotFoundError (returns an empty dict) and json.JSONDecodeError (returns an empty dict).

save_snippets(filepath, data): This function takes the snippet data dictionary and writes it to snippets.json, formatting it with an indent for readability.

add_snippet(data, lang, name, code): This is a pure function that takes the data dictionary and the new snippet details. It adds the snippet (or overwrites an existing one) and returns the modified dictionary.

get_snippet(data, lang, name): A pure function that retrieves a snippet. It returns the code string if found, and None if the language or snippet name doesn't exist.

delete_snippet(data, lang, name): A pure function that removes a snippet. It handles cleaning up empty language categories if the last snippet for a language is removed.

search_snippets(data, term): A pure function that searches all snippet names for a given term and returns a formatted string of matches.

format_snippet_list(data, lang=None): A pure function that builds a nicely formatted string for printing. It can list all snippets grouped by language, or all snippets for a single language.

print_menu(): A simple print function that shows the interactive menu options.

test_project.py: This file contains all the pytest tests for the custom functions.

It tests a total of 7 functions: add_snippet, get_snippet, delete_snippet, search_snippets, format_snippet_list, load_snippets, and save_snippets.

It uses a pytest fixture, sample_data, to provide a consistent, clean dictionary for each test, ensuring tests are isolated.

It uses the tmp_path fixture to test the file I/O functions (load_snippets and save_snippets) without creating or deleting real files in the project directory.

requirements.txt: A simple text file listing the single dependency, pyperclip.

Design Choices and Rationale

Several key design decisions were made during the development of this project.

Interactive REPL vs. CLI Arguments: The project was initially designed as a command-line tool using sys.argv. I refactored this to an interactive while loop (a REPL) because it provides a much friendlier user experience. Instead of forcing the user to re-run the program for every command, the interactive menu allows for a continuous session, making it feel more like a real application.

Data Storage (JSON): I chose JSON (snippets.json) for data persistence because it is lightweight, human-readable, and a native part of the Python standard library (the json module). This avoids the need for a more complex database like SQLite for a project of this scale and makes it easy for a user to inspect or even manually edit the saved data if needed.

Separation of Logic from I/O: A key design choice was to make the core logic functions (add_snippet, get_snippet, delete_snippet, etc.) "pure." These functions do not print or input anything. They simply take data, process it, and return data. All user interaction (printing menus, getting input()) is handled only in the main function. This design made the project much easier to test with pytest, as the test functions can call the logic functions directly without needing to simulate user input. This separation of concerns is a core tenet of good software design.

pyperclip Integration: To make the tool genuinely useful, I added the pyperclip library. A snippet manager's primary goal is to save time, and automatically copying the code to the clipboard is a critical part of that workflow. This justified using an external library and a requirements.txt file, which is also a requirement for the project.

Data Structure: The snippets are stored in a nested dictionary: {"language": {"snippet_name": "code"}}. This structure was chosen because it's fast to access a snippet (O(1) average time complexity) if you know the language and name. It also makes it easy to group snippets by language when listing them.