"""
Code written by Kevin Sylvia (3/10/26) for CS361 W2026
This microservice listens for an ISBN from the 'isbn_request.txt' file,
looks up the requested book title using Open Library,
and responds with the book title or an error message,
writing the response to 'isbn_response.txt'.
"""

import json
import os
import re
import time
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

input_file = 'isbn_request.txt'
output_file = 'isbn_response.txt'

def normalize_isbn(isbn):
    """
    removes spaces and hyphens, then validates ISBN-10 or ISBN-13 format
    """
    cleaned = re.sub(r'[-\s]', '', isbn).upper()

    if re.fullmatch(r'\d{13}', cleaned):
        return cleaned
    if re.fullmatch(r'\d{9}[\dX]', cleaned):
        return cleaned
    return None

def find_book_title(isbn):
    """
    looks up a book title from Open Library by ISBN
    """
    url = f'https://openlibrary.org/isbn/{isbn}.json'
    with urlopen(url, timeout=10) as response:
        payload = json.loads(response.read().decode('utf-8'))
    return payload.get('title')

print('Microservice started. Waiting for requests...')
while True:
    time.sleep(1)
    if os.path.exists(input_file) and os.path.getsize(input_file) > 0:
        with open(input_file, 'r+') as file:
            raw_isbn = file.read().strip()
            file.seek(0)
            file.truncate()

        print(f'Received request for ISBN: {raw_isbn}')

        response_text = ''
        normalized_isbn = normalize_isbn(raw_isbn)

        if not normalized_isbn:
            response_text = 'Error: Invalid ISBN format. Use ISBN-10 or ISBN-13.'
        else:
            try:
                title = find_book_title(normalized_isbn)
                if title:
                    response_text = title
                else:
                    response_text = 'Book not found'
            except (HTTPError, URLError, TimeoutError, json.JSONDecodeError):
                response_text = 'Book not found'
            except Exception as error:
                response_text = f'Error: {error}'

        with open(output_file, 'w') as file:
            file.write(response_text)

        print(f'Response written: {response_text}')
