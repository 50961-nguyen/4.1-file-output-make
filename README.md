## Setup
- `file_io_make2.py`

## Instructions
Create a program that:
1. **Reads** an encrypted message from a file called `encrypted_message.txt`
2. **Processes** it by decrypting using a Caesar cipher (shift of 3)
3. **Writes** the decrypted message to a new file called `decrypted_message.txt`

### Context of Caesar Cihper
A Caesar cipher shifts each letter by a fixed number of positions in the alphabet. For example, with a shift of 3, 'A' becomes 'D', 'B' becomes 'E', etc. Non-alphabetic characters (spaces, punctuation, numbers) remain unchanged.

### Example — Decrypting `"FRCB"` (shift of 3)

The encrypted word `"FRCB"` decrypts to `"COZY"`.

| Encrypted | `ord(char)` | `- ord('A')` | `- shift (3)` | `% 26`          | `+ ord('A')` | Decrypted |
|-----------|-------------|--------------|----------------|-----------------|--------------|-----------|
| `F`       | 70          | 5            | 2              | 2               | 67           | `C`       |
| `R`       | 82          | 17           | 14             | 14              | 79           | `O`       |
| `C`       | 67          | 2            | **-1**         | **25** ← wraps! | 90           | `Z`       |
| `B`       | 66          | 1            | **-2**         | **24** ← wraps! | 89           | `Y`       |

> For `C` and `B`, subtracting the shift produces a negative number. Without `% 26` this would be an invalid index — the modulo wraps it back into the range 0–25, landing on the correct letter at the end of the alphabet.

---

### Hints
**Step 1 – Read the file**
Open `encrypted_message.txt` in read mode and store its contents in a variable (e.g., `content`).

**Step 2 – Loop through each character**
Use a `for` loop to go through every character in `content` one at a time.

**Step 3 – Check if the character is a letter**
Use the string method `.isalpha()` to check whether the current character is a letter. Non-letters (spaces, punctuation, newlines) should be added to your result unchanged.

**Step 4 – Preserve uppercase and lowercase**
Use `.isupper()` or `.islower()` to check the case of the letter. You will need to handle uppercase and lowercase separately so the case is preserved after decryption.

**Step 5 – Shift the character back using `ord()` and `chr()`**
- `ord(char)` gives you the integer (ASCII value) of a character.
- `chr(number)` converts an integer back to a character.
- To **decrypt** a Caesar cipher with a shift of 3, subtract 3 from the character's position in the alphabet.
- Use `ord('A')` as the base for uppercase letters and `ord('a')` for lowercase letters.

**Step 6 – Wrap around the alphabet with `%`**
After subtracting the shift, use `% 26` to wrap around. For example, `'A'` shifted back by 3 should become `'X'`, not a symbol outside the alphabet.

> Formula: `chr((ord(char) - ord('A') - shift) % 26 + ord('A'))`

**Step 7 – Build the decrypted string**
Concatenate each decrypted (or unchanged) character onto a result string, then write the final result to `decrypted_message.txt`.

### Starter Code
```python
def main():
    shift = 3
    # Step 1: Read the encrypted message
    
    # Step 2 & 3: Loop through each character and decrypt
    
            # Step 4: Determine the base (uppercase or lowercase)
            

            # Step 5 & 6: Shift the character back and wrap with % 26, or leave unchanged if not letter
            


    # Step 7: Write the decrypted message to a new file
    


if __name__ == "__main__":
    main()
```

---

### encrypted_message.txt
```plaintext
Lq wkh urdulqj zlqg
wuhhv gdqfh wr dq xqkhdug vrqj
dqg vzdb wr wkh wxqh.
```

### Expected decrypted_message.txt
```plaintext
In the roaring wind
trees dance to an unheard song
and sway to the tune.
```
Fun Fact, you are going to decipher a Haiku!

NOTE: if you want to do the extension task, submit the main task first for marks! 
---

## Extension (Not for Marks)

Right now the shift is always `3`. Make the program flexible by asking the user for the shift value.

### Requirements
1. **Ask** the user to enter a shift value (a whole number).
2. **Read** the encrypted message from `encrypted_message.txt`.
3. **Decrypt** it using a Caesar cipher with the shift the user entered.
4. **Write** the decrypted message to `decrypted_message.txt`.

### Hints
- `int(input("Enter the shift value: "))` asks the user for a number and converts it to an `int`.
- Your decryption formula from the main task works for any shift. Replace the `3` with your shift variable.
- The `% 26` still wraps letters around the alphabet. A shift of `29` gives the same result as a shift of `3`.
- **Challenge:** use `try` / `except ValueError` to handle input that is not a number.

### Example
Replace the contents of `encrypted_message.txt` with this message. It was encrypted with a shift of `5`:
```plaintext
Mjqqt, Btwqi! Cde
```

Run the program and enter `5`:
```plaintext
Enter the shift value: 5
```

The contents of `decrypted_message.txt` should now be:
```plaintext
Hello, World! Xyz
```
