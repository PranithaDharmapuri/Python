# 👉 Python never works directly with files (notes.txt is file)--->managed by the OS
# 👉 Python always works through a file object  (f is the file object) ---->python level abstraction


f=open("notes.txt","r")
print(f.read())
f.close()

