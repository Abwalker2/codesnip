import pytest
from project import (
    add_snippet, 
    get_snippet, 
    delete_snippet, 
    search_snippets, 
    format_snippet_list, 
    load_snippets, 
    save_snippets
)
import json
import os
import copy  # Import the copy module

@pytest.fixture
def sample_data():
    """Provides a clean, sample data dictionary for testing."""
    # This fixture returns the base data.
    return {
        "python": {
            "list_comp": "[x for x in items]",
            "read_file": "with open('f.txt', 'r') as f: f.read()"
        },
        "javascript": {
            "arrow": "() => {}"
        }
    }

@pytest.fixture
def tmp_file(tmp_path):
    """Creates a temporary file path for testing file I/O."""
    return tmp_path / "test_snippets.json"

def test_add_snippet(sample_data):
    """Tests adding a new lang, existing lang, and overwriting."""
    # Test new lang
    data = {}
    data = add_snippet(data, "go", "http_get", "http.Get(url)")
    assert "go" in data
    assert "http_get" in data["go"]
    assert data["go"]["http_get"] == "http.Get(url)"

    # Test existing lang (using a deep copy)
    data = add_snippet(copy.deepcopy(sample_data), "python", "new_func", "def func(): pass")
    assert "new_func" in data["python"]
    assert data["python"]["new_func"] == "def func(): pass"
    assert len(data["python"]) == 3

    # Test overwrite (using a deep copy)
    data = add_snippet(copy.deepcopy(sample_data), "python", "list_comp", "OVERWRITTEN")
    assert data["python"]["list_comp"] == "OVERWRITTEN"
    assert len(data["python"]) == 2  # This is the line that was failing

def test_get_snippet(sample_data):
    """Tests getting an existing, non-existent, and non-existent lang snippet."""
    # Test exists
    snippet = get_snippet(sample_data, "python", "read_file")
    assert snippet == "with open('f.txt', 'r') as f: f.read()"

    # Test snippet not found
    snippet = get_snippet(sample_data, "python", "no_such_key")
    assert snippet is None

    # Test lang not found
    snippet = get_snippet(sample_data, "ruby", "no_such_lang")
    assert snippet is None

def test_delete_snippet(sample_data):
    """Tests deleting snippets, including removing empty language keys."""
    # Test delete and remove empty lang (using a deep copy)
    data, deleted = delete_snippet(copy.deepcopy(sample_data), "javascript", "arrow")
    assert deleted == "() => {}"
    assert "javascript" not in data  # Lang is removed as it's now empty

    # Test delete but leave lang (using a deep copy)
    data, deleted = delete_snippet(copy.deepcopy(sample_data), "python", "list_comp")
    assert deleted == "[x for x in items]"
    assert "python" in data
    assert "list_comp" not in data["python"]
    assert "read_file" in data["python"]

    # Test delete not found (using a deep copy)
    data, deleted = delete_snippet(copy.deepcopy(sample_data), "python", "no_such_key")
    assert deleted is None
    # Check against the original, unmodified fixture
    assert data == sample_data

def test_search_snippets(sample_data):
    """Tests searching for snippets by name."""
    # Test found
    results = search_snippets(sample_data, "file")
    assert "read_file" in results
    assert "[python]" in results
    assert "list_comp" not in results

    # Test multiple (using a deep copy)
    data = add_snippet(copy.deepcopy(sample_data), "javascript", "file_utils", "...")
    results = search_snippets(data, "file")
    assert "[python] read_file" in results
    assert "[javascript] file_utils" in results

    # Test not found
    results = search_snippets(sample_data, "xyz")
    assert results == ""

    # Test case insensitive
    results = search_snippets(sample_data, "READ_FILE")
    assert "read_file" in results

def test_format_snippet_list(sample_data):
    """Tests formatting the list of snippets, both all and filtered by lang."""
    # Test list all
    output = format_snippet_list(sample_data)
    assert "--- All Snippets ---" in output
    assert "[javascript]" in output
    assert "- arrow" in output
    assert "[python]" in output
    assert "- list_comp" in output

    # Test list one lang
    output = format_snippet_list(sample_data, "python")
    assert "--- Snippets for [python] ---" in output
    assert "- list_comp" in output
    assert "- read_file" in output
    assert "[javascript]" not in output

    # Test list empty
    output = format_snippet_list({})
    assert output == "No snippets saved."
    
def test_load_snippets(tmp_file, sample_data):
    """Tests loading snippets from a file, including non-existent and invalid."""
    # Test load non-existent
    data = load_snippets(tmp_file)
    assert data == {}

    # Test load valid
    with open(tmp_file, "w") as f:
        json.dump(sample_data, f)
    data = load_snippets(tmp_file)
    assert data == sample_data

    # Test load invalid json
    with open(tmp_file, "w") as f:
        f.write("this is not json")
    data = load_snippets(tmp_file)
    assert data == {}

def test_save_snippets(tmp_file, sample_data):
    """Tests that save_snippets correctly writes data to a file."""
    save_snippets(tmp_file, sample_data)
    assert os.path.exists(tmp_file)
    with open(tmp_file, "r") as f:
        loaded_data = json.load(f)
    assert loaded_data == sample_data