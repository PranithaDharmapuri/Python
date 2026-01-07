# This method can close the file itself without explicit close statement

with open("notes.txt","a") as f:
    f.write("\nWith open file example")
    