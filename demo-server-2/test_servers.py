import pytest

import files_server
import notes_server
import web_server


@pytest.fixture(autouse=True)
def practice_area(tmp_path, monkeypatch):
    """Point the servers at a temporary folder, so your real files are safe."""
    monkeypatch.setattr(files_server, "SANDBOX", tmp_path.resolve())
    monkeypatch.setattr(notes_server, "DB", tmp_path / "test.db")
    notes_server.run_sql("CREATE TABLE notes (id INTEGER PRIMARY KEY, text TEXT)")


def test_write_file(tmp_path):
    files_server.write_file("a.txt", "hi")
    assert (tmp_path / "a.txt").read_text() == "hi"


def test_read_file(tmp_path):
    (tmp_path / "a.txt").write_text("hi")
    assert files_server.read_file("a.txt") == "hi"


def test_list_dir(tmp_path):
    (tmp_path / "a.txt").write_text("hi")
    assert "a.txt" in files_server.list_dir(".")


def test_fetch_url_refuses_file_links():
    with pytest.raises(ValueError):
        web_server.fetch_url("file:///C:/Windows/win.ini")


def test_add_note():
    notes_server.add_note("Buy milk")
    assert notes_server.run_sql("SELECT text FROM notes") == [("Buy milk",)]


def test_query_notes():
    notes_server.run_sql("INSERT INTO notes (text) VALUES ('Buy milk')")
    assert "Buy milk" in notes_server.query_notes("SELECT * FROM notes")[0]


# Your turn: test_delete_file
def test_delete_file(tmp_path):
    (tmp_path / "a.txt").write_text("hi")
    files_server.delete_file("a.txt")
    assert not (tmp_path / "a.txt").exists()
