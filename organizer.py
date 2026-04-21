import os
import shutil
from datetime import datetime

# ============================================================
#   FILE ORGANIZER BOT v1.0
#   Built by: [Muhammad Nadeem]
#    Sorts all files in a folder into subfolders
# ============================================================

# ── File type categories ─────────────────────────────────────
FILE_TYPES = {
    'Images'     : ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp', '.ico'],
    'Videos'     : ['.mp4', '.avi', '.mov', '.mkv', '.flv', '.wmv', '.webm'],
    'Audio'      : ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a'],
    'Documents'  : ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.xls', '.pptx', '.csv'],
    'Code'       : ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.json', '.xml'],
    'Archives'   : ['.zip', '.rar', '.7z', '.tar', '.gz'],
    'Executables': ['.exe', '.msi', '.bat', '.sh'],
}

# ── Helper: find category for a file ─────────────────────────
def get_category(filename):
    ext = os.path.splitext(filename)[1].lower()
    for category, extensions in FILE_TYPES.items():
        if ext in extensions:
            return category
    return 'Others'   # anything not matched goes here

# ── Main organizer function ───────────────────────────────────
def organize_folder(folder_path):

    # Validate folder
    if not os.path.exists(folder_path):
        print(f"❌  Folder not found: {folder_path}")
        return

    print("=" * 55)
    print("   FILE ORGANIZER BOT v1.0")
    print("=" * 55)
    print(f"📂  Target folder : {folder_path}")
    print(f"🕐  Started at    : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 55)

    # Counters for report
    moved        = 0
    skipped      = 0
    errors       = 0
    category_count = {}

    # Loop through every file in the folder
    all_items = os.listdir(folder_path)

    for filename in all_items:

        # Full path of this file
        src_path = os.path.join(folder_path, filename)

        # Skip subfolders — only process files
        if os.path.isdir(src_path):
            skipped += 1
            continue

        # Skip hidden files
        if filename.startswith('.'):
            skipped += 1
            continue

        # Find which category this file belongs to
        category = get_category(filename)

        # Create the category subfolder if it doesn't exist
        dest_folder = os.path.join(folder_path, category)
        os.makedirs(dest_folder, exist_ok=True)

        # Build destination path
        dest_path = os.path.join(dest_folder, filename)

        # Handle duplicate filenames — rename with a number
        if os.path.exists(dest_path):
            name, ext = os.path.splitext(filename)
            counter = 1
            while os.path.exists(dest_path):
                dest_path = os.path.join(dest_folder, f"{name}_{counter}{ext}")
                counter += 1

        # Move the file
        try:
            shutil.move(src_path, dest_path)
            moved += 1
            category_count[category] = category_count.get(category, 0) + 1
            print(f"  ✅  {filename:<40} → {category}/")
        except Exception as e:
            errors += 1
            print(f"  ❌  Could not move {filename}: {e}")

    # ── Final Report ──────────────────────────────────────────
    print("\n" + "=" * 55)
    print("   📊  ORGANIZATION REPORT")
    print("=" * 55)

    if category_count:
        for category, count in sorted(category_count.items()):
            bar = "█" * count
            print(f"  {category:<15} {bar} ({count} files)")
    else:
        print("  No files were moved.")

    print("-" * 55)
    print(f"  ✅  Moved   : {moved} files")
    print(f"  ⏭️   Skipped : {skipped} items (folders/hidden)")
    print(f"  ❌  Errors  : {errors}")
    print(f"  🕐  Done at : {datetime.now().strftime('%H:%M:%S')}")
    print("=" * 55)
    print("🎉  Your folder is now organized!")

# ── Create a TEST folder with dummy files ─────────────────────
def create_test_folder():
    """Creates a messy test folder so you can see the bot in action"""

    test_path = os.path.join(os.path.dirname(__file__), 'test_messy_folder')
    os.makedirs(test_path, exist_ok=True)

    # List of fake messy files to create
    test_files = [
        'photo1.jpg', 'photo2.png', 'screenshot.jpeg',
        'report.pdf', 'notes.txt', 'budget.xlsx', 'presentation.pptx',
        'video1.mp4', 'tutorial.mkv',
        'song.mp3', 'podcast.wav',
        'script.py', 'webpage.html', 'styles.css', 'data.json',
        'backup.zip', 'archive.rar',
        'setup.exe',
        'randomfile.xyz', 'anotherfile.abc'
    ]

    for fname in test_files:
        open(os.path.join(test_path, fname), 'w').close()  # creates empty file

    print(f"✅  Test folder created at: {test_path}")
    print(f"📁  {len(test_files)} messy files created — now organizing...\n")

    return test_path

# ============================================================
#   RUN
# ============================================================

# Step 1: create a fake messy folder for testing
test_folder = create_test_folder()

# Step 2: organize it!
organize_folder(test_folder)