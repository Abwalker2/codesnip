import sys
import json
import os
import pyperclip

SNIPPET_FILE = "snippets.json"

def main():
    """
    Main entrypoint for the CodeSnip interactive CLI.
    """
    snippet_data = load_snippets(SNIPPET_FILE)
    print("Welcome to CodeSnip!")

    while True:
        print_menu()
        command = input("Enter your choice: ").strip().lower()

        try:
            if command == "add":
                lang = input("Enter language: ").strip()
                name = input("Enter snippet name: ").strip()
                code = input("Enter code: ").strip()
                if not lang or not name or not code:
                    print("\nError: Language, name, and code cannot be empty.")
                    continue
                
                snippet_data = add_snippet(snippet_data, lang, name, code)
                save_snippets(SNIPPET_FILE, snippet_data)
                print(f"\nSuccessfully added: [{lang}] {name}")

            elif command == "get":
                lang = input("Enter language: ").strip()
                name = input("Enter snippet name: ").strip()
                if not lang or not name:
                    print("\nError: Language and name cannot be empty.")
                    continue

                snippet = get_snippet(snippet_data, lang, name)
                
                if not snippet:
                    print(f"\nError: Snippet not found: [{lang}] {name}")
                    continue

                try:
                    pyperclip.copy(snippet)
                    print(f"\n--- Copied [{lang}] {name} to clipboard ---")
                    print(snippet)
                except pyperclip.PyperclipException:
                    print(f"\n--- Found [{lang}] {name} (Could not copy to clipboard) ---")
                    print(snippet)

            elif command == "del" or command == "delete":
                lang = input("Enter language: ").strip()
                name = input("Enter snippet name: ").strip()
                if not lang or not name:
                    print("\nError: Language and name cannot be empty.")
                    continue

                snippet_data, deleted = delete_snippet(snippet_data, lang, name)
                
                if deleted:
                    save_snippets(SNIPPET_FILE, snippet_data)
                    print(f"\nSuccessfully deleted: [{lang}] {name}")
                else:
                    print(f"\nError: Snippet not found: [{lang}] {name}")

            elif command == "list":
                lang = input("Enter language (or press Enter for all): ").strip().lower()
                lang_filter = lang if lang else None
                print("\n" + format_snippet_list(snippet_data, lang_filter))

            elif command == "search":
                term = input("Enter search term: ").strip()
                if not term:
                    print("\nError: Search term cannot be empty.")
                    continue
                
                results = search_snippets(snippet_data, term)
                if not results:
                    print(f"\nNo snippets found matching '{term}'.")
                else:
                    print(f"\n--- Search results for '{term}' ---")
                    print(results)

            elif command == "exit":
                print("Exiting CodeSnip. Goodbye!")
                sys.exit(0)

            else:
                print("\nInvalid command. Please choose from the options above.")
        
        except (EOFError, KeyboardInterrupt):
            print("\nExiting CodeSnip. Goodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")

def load_snippets(filepath):
    """
    Loads snippets from the JSON file.
    Returns {} if file not found or is corrupt.
    """
    if not os.path.exists(filepath):
        return {}
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        # On error, just return empty and let it be overwritten on save
        return {}

def save_snippets(filepath, data):
    """
    Saves snippets dict to a JSON file.
    """
    try:
        with open(filepath, "w") as f:
            json.dump(data, f, indent=4)
    except IOError as e:
        print(f"Error: Could not save snippets to {filepath}: {e}")
        sys.exit(1)

def add_snippet(data, lang, name, code):
    """
    Adds a new snippet to the data dict. Returns the modified dict.
    """
    lang = lang.lower()
    name = name.lower()
    data.setdefault(lang, {})[name] = code
    return data

def get_snippet(data, lang, name):
    """
    Retrieves a single snippet from the data.
    Returns the snippet string or None.
    """
    lang = lang.lower()
    name = name.lower()
    return data.get(lang, {}).get(name)

def delete_snippet(data, lang, name):
    """
    Deletes a snippet from the data.
    Returns a tuple of (modified_data, deleted_code or None).
    """
    lang = lang.lower()
    name = name.lower()
    if lang in data and name in data[lang]:
        deleted_snippet = data[lang].pop(name)
        if not data[lang]:
            del data[lang]
        return data, deleted_snippet
    return data, None

def search_snippets(data, term):
    """
    Searches snippet names for a given term.
    Returns a formatted string of matches.
    """
    term = term.lower()
    matches = []
    for lang, snippets in data.items():
        for name in snippets:
            if term in name:
                matches.append(f"  - [{lang}] {name}")
    
    return "\n".join(matches)

def format_snippet_list(data, lang=None):
    """
    Returns a formatted string of all snippets.
    Filters by lang if provided.
    """
    if not data:
        return "No snippets saved."

    output_lines = []
    if lang:
        lang = lang.lower()
        if lang in data:
            output_lines.append(f"--- Snippets for [{lang}] ---")
            for name in sorted(data[lang]):
                output_lines.append(f"  - {name}")
        else:
            return f"No snippets found for language: {lang}"
    else:
        output_lines.append("--- All Snippets ---")
        for lang_key in sorted(data):
            output_lines.append(f"  [{lang_key}]")
            for name in sorted(data[lang_key]):
                output_lines.append(f"    - {name}")
    
    return "\n".join(output_lines)

def print_menu():
    """Prints the interactive menu."""
    print("\n--- CodeSnip Menu ---")
    print("  add    - Add a new snippet")
    print("  get    - Get and copy a snippet")
    print("  del    - Delete a snippet")
    print("  search - Search for snippets by name")
    print("  list   - List all snippets")
    print("  exit   - Exit the program")

if __name__ == "__main__":
    main()