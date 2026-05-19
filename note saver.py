FILE_NAME = "notes.txt"
def add_note():
 note = input("Enter your note: ")
 with open(FILE_NAME, "a") as file:
 file.write(note + "\n")
 print(" Note saved successfully!\n")
def read_notes():
 try:
 with open(FILE_NAME, "r") as file:
 notes = file.readlines()
 if not notes:
 print(" No notes found.\n")
 else:
 print("\n Your Notes:\n")
 for I, note in enumerate(notes, start=1):
   print(f"{i}. {note.strip()}")
 print()
       except FileNotFoundError:
 print(" No notes file found. Add notes first.\n")
def main():
 while True:
    print("===== Notes Saver =====")
    print("1. Add Note")
    print("2. Read Notes")
    print("3. Exit")
 choice = input("Enter your choice: ")
 if choice == "1":
  add_note()
 elif choice == "2":
  read_notes()
 elif choice == "3":
   print(" Exiting program...")
   break
 else:
   print(" Invalid choice. Try again.\n")
main()