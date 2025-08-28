from utils import db, log_activity

notes_col = db["notes"]

@log_activity
def add_note(title, content):
    note = {"title": title, "content": content}
    notes_col.insert_one(note)
    print("✅ Note added!")

@log_activity
def view_notes():
    for note in notes_col.find():
        print(f"- {note['title']}: {note['content']}")

@log_activity
def delete_note(title):
    result = notes_col.delete_one({"title": title})
    if result.deleted_count:
        print("🗑️ Note deleted")
    else:
        print("❌ Note not found")
