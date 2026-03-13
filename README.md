# ISBN Microservice Communication

A microservice using text files as the communication pipeline to provide a book title from an ISBN for other projects/programs.

All communication happens through two files in the same directory as `isbnMicro.py`:

- `isbn_request.txt`
- `isbn_response.txt`
* Both files must be created. File names can be changed, just make sure to adjust `isbnMicro.py` to reflect that change.
* If using `isbnUi.py` to test, update the file names there too if you rename them.
- The service validates ISBN-10 and ISBN-13 formats before making a lookup.

---

Current features:
Looks up a book title from Open Library using a valid ISBN and returns either the title or an error message.

---

## How to run

1. Make sure `isbnMicro.py`, `isbnUi.py`, `isbn_request.txt`, and `isbn_response.txt` are in the same directory.
2. Start the microservice in a terminal:
	python isbnMicro.py
3. In a separate terminal, run the UI program to send ISBN requests and receive responses:
	python isbnUi.py

---

Example UI file included to demonstrate calling the microservice:
- `isbnUi.py`
