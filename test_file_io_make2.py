from file_io_make2 import main

ENCRYPTED = "Lq wkh urdulqj zlqg\nwuhhv gdqfh wr dq xqkhdug vrqj\ndqg vzdb wr wkh wxqh."
DECRYPTED = "In the roaring wind\ntrees dance to an unheard song\nand sway to the tune."

written_output = ""


class MockInputFile:
    def read(self):
        return ENCRYPTED

    def write(self, text):
        assert False, "Do not write to encrypted_message.txt"


class MockOutputFile:
    def read(self):
        assert False, "Do not read from decrypted_message.txt"

    def write(self, text):
        global written_output
        written_output = text


class MockOpen:
    def __init__(self, file_name, *args, **kwargs):
        assert file_name in ["encrypted_message.txt", "decrypted_message.txt"], \
            f"Unexpected filename '{file_name}'. Use 'encrypted_message.txt' and 'decrypted_message.txt'"
        self.file_name = file_name

    def __enter__(self):
        if self.file_name == "encrypted_message.txt":
            return MockInputFile()
        return MockOutputFile()

    def __exit__(self, *args, **kwargs):
        pass


def test_full_decryption(monkeypatch):
    """The entire encrypted poem decrypts to the expected output."""
    global written_output
    written_output = ""
    monkeypatch.setattr("builtins.open", MockOpen)
    main()
    assert written_output == DECRYPTED, f"Expected:\n{DECRYPTED}\n\nGot:\n{written_output}"


def test_preserves_non_alpha(monkeypatch):
    """Spaces, newlines, and punctuation are unchanged."""
    global written_output
    written_output = ""
    monkeypatch.setattr("builtins.open", MockOpen)
    main()
    assert " " in written_output, "Spaces should be preserved in the decrypted message"
    assert "\n" in written_output, "Newlines should be preserved in the decrypted message"
    assert "." in written_output, "Punctuation (.) should be preserved in the decrypted message"


def test_preserves_case(monkeypatch):
    """Uppercase letters decrypt to uppercase, lowercase to lowercase."""
    global written_output
    written_output = ""
    monkeypatch.setattr("builtins.open", MockOpen)
    main()
    assert written_output[0].isupper(), "First letter 'I' should be uppercase"
    assert written_output[1].islower(), "Second letter 'n' should be lowercase"


def test_wrap_around(monkeypatch):
    """Letters near the start of the alphabet wrap correctly (e.g. 'b' -> 'y')."""
    global written_output
    written_output = ""
    monkeypatch.setattr("builtins.open", MockOpen)
    main()
    # 'vzdb' in the encrypted text contains 'b' which wraps around to 'y', spelling 'sway'
    assert "sway" in written_output, "'vzdb' should decrypt to 'sway' (wrap-around case)"

