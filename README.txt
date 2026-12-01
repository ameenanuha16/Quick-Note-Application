QUICK NOTE APPLICATION
======================

Features
--------
1. Write a note.
2. Save it using a Python Flask backend.
3. Store notes in an SQLite database.
4. Display saved notes on the same page.
5. Delete a note.

Files
-----
app.py                 Python backend
templates/index.html   Webpage structure
static/style.css       Page design
requirements.txt       Python package required

HOW TO RUN ON WINDOWS
---------------------
1. Extract the ZIP file.
2. Open the Quick_Note_Application folder.
3. Click the folder address bar, type cmd, and press Enter.
4. In the command window, type:

   py -m pip install -r requirements.txt

5. After installation, type:

   py app.py

6. Keep that window open. Open Chrome or Edge and visit:

   http://127.0.0.1:5000

7. Write a note and click Save note. It should appear under Saved notes.
8. Refresh the page. Your note should still be there because it is saved
   in the SQLite database file named notes.db.

STOP THE SERVER
---------------
Click the command window and press Ctrl + C.

NOTE
----
The notes.db file is created automatically the first time the app runs.
Do not delete it if you want to keep your saved notes.
