import time
import random
import os
import re

# --- Sample verses ---
BIBLE = {
    "John 3:16": "For God so loved the world that He gave His one and only Son, that whoever believes in Him shall not perish but have eternal life.",
    "Proverbs 3:5": "Trust in the Lord with all your heart and lean not on your own understanding.",
    "Psalm 23:1": "The Lord is my shepherd, I lack nothing.",
    "Philippians 4:13": "I can do all things through Christ who strengthens me.",
    "Romans 8:28": "And we know that in all things God works for the good of those who love Him, who have been called according to His purpose.",
    "Isaiah 40:31": "But those who hope in the Lord will renew their strength. They will soar on wings like eagles.",
    "Jeremiah 29:11": "For I know the plans I have for you, declares the Lord, plans to prosper you and not to harm you.",
    "Matthew 6:33": "But seek first the kingdom of God and His righteousness, and all these things will be added to you.",
    "1 Corinthians 13:13": "And now these three remain: faith, hope and love. But the greatest of these is love.",
    "Ephesians 4:32": "Be kind and compassionate to one another, forgiving each other, just as in Christ God forgave you.",
    "James 1:5": "If any of you lacks wisdom, you should ask God, who gives generously to all without finding fault, and it will be given to you.",
    "Psalm 46:1": "God is our refuge and strength, an ever-present help in trouble.",
    "Matthew 11:28": "Come to me, all you who are weary and burdened, and I will give you rest.",
    "John 14:6": "Jesus answered, 'I am the way and the truth and the life. No one comes to the Father except through me.'",
    "Romans 12:2": "Do not conform to the pattern of this world, but be tyransformed by the renewing of your mind.",
    "1 Peter 5:7": "Cast all your anxiety on Him because He cares for you.",
    "Psalm 91:2": "I will say of the Lord, He is my refuge and my fortress, my God, in whom I trust.",
    "Galatians 5:22": "But the fruit of the Spirit is love, joy, peace, patience, kindness, goodness, faithfulness.",
    "Colossians 3:23": "Whatever you do, work at it with all your heart, as working for the Lord, not for human masters.",
    "John 8:12": "Jesus said, 'I am the light of the world. Whoever follows me will never walk in darkness, but will have the light of life.'"
}

# --- Data Structures ---
bookmarks = {}
search_history = []

# --- Utility Functions ---
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def type_text(text, delay=0.03):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def loading_effect(msg="Loading"):
    print(msg, end="")
    for _ in range(3):
        time.sleep(0.3)
        print(".", end="", flush=True)
    print("\n")

# --- basta parang intro ---
def show_logo():
    clear()
    bible_art = r"""
          _______
         /       /,
        /       //
       /______//
      (______(/
        ____  _ _     _ _     _    
       |  _ \(_) |   (_) |   | |    
       | |_) |_| |__  _| |__ | | ___
       |  _ <| | '_ \| | '_ \| |/ _ \
       | |_) | | |_) | | |_) | |  __/
       |____/|_|_.__/|_|_.__/|_|\___|
            
    """
    type_text(bible_art, 0.0015)
    print("\n============================")
    type_text("            Bible", 0.005)
    print("============================\n")
    time.sleep(0.5)
    type_text("Type 'help' to see all commands\n", 0.02)


def main_menu():
    print("""
[1] Search Verse
[2] Verse of the Day
[3] Bookmarks
[4] Search History
[5] Help
[0] Exit
""")


# reference key for exact matching.
def normalize_text_for_keyword(text):
    # Remove all non alphabetic/space characters and convert to lower case
    return re.sub(r'[^a-z ]', '', text.lower()).strip()

def normalize_ref_for_exact_match(text):
    # only letters and numbers, which allows for robust matching
    # regardless of spaces, dashes, or punctuation (like 1st John vs 1 John).
    return re.sub(r'[^a-z0-9]', '', text.lower())

def search_verse():
    clear()
    # Read the input and strip any surrounding quotes/whitespace
    raw_query = input("Enter a keyword or reference (ex: John 3:16 or love): ").strip()
    query = raw_query.strip('"').strip("'").lower() 
    
    loading_effect("Searching")
    results = []

    # Prepare query for two types of search:
    # 1. Strict reference match (no spaces/punctuation except colon)
    query_ref_clean = normalize_ref_for_exact_match(query)
    
    # 2. Keyword/phrase search (only letters and spaces)
    query_keyword_clean = normalize_text_for_keyword(query)


    for ref, verse in BIBLE.items():
        # Prepare reference for strict match (no spaces/punctuation)
        ref_ref_clean = normalize_ref_for_exact_match(ref) 
        
        # Prepare verse for keyword search
        verse_keyword_clean = normalize_text_for_keyword(verse)
        
        # Check 1: STRICT REFERENCE MATCH 
        # e.g., 'romans122' in 'romans122' OR 'isaiah4031' in 'isaiah4031'
        if query_ref_clean in ref_ref_clean:
            results.append((ref, verse))
            continue # Skip keyword check if it's an exact reference match

        # Check 2: KEYWORD MATCH (on the verse text)
        # e.g., 'love' in 'for god so loved the world...'
        if query_keyword_clean and query_keyword_clean in verse_keyword_clean:
            results.append((ref, verse))
            continue
            
        # Check 3: KEYWORD MATCH on the book/chapter part of the reference (e.g. searching for 'john')
        if query_keyword_clean and query_keyword_clean in normalize_text_for_keyword(ref):
             results.append((ref, verse))
             continue
             
    # Use a set to remove duplicates if a verse was matched by both keyword and reference
    unique_results = []
    seen_refs = set()
    for ref, verse in results:
        if ref not in seen_refs:
            unique_results.append((ref, verse))
            seen_refs.add(ref)

    if unique_results:
        print("Results:\n")
        for ref, verse in unique_results:
            print(f"[{ref}] {verse}\n")
        
        # Only offer to bookmark the first result
        choice = input("Add first result to bookmarks? (y/n): ").lower()
        if choice == "y":
            bookmarks[unique_results[0][0]] = unique_results[0][1]
            print("Verse bookmarked!\n")
    else:
        print("No matches found.\n")

    if query not in search_history:
        search_history.append(query)
        if len(search_history) > 5:
            search_history.pop(0)

def verse_of_the_day():
    clear()
    ref, verse = random.choice(list(BIBLE.items()))
    type_text("Today's Verse\n", 0.03)
    print(f"[{ref}] {verse}\n")
    choice = input("Bookmark this verse? (y/n): ").lower()
    if choice == "y":
        bookmarks[ref] = verse
        print("Bookmarked!\n")

def view_bookmarks():
    clear()
    if not bookmarks:
        print("No bookmarks yet.\n")
        return
    print("Your Bookmarks:\n")
    for ref, verse in bookmarks.items():
        print(f"{ref} — {verse}\n")
    input("Press Enter to go back...")

def view_history():
    clear()
    if not search_history:
        print("No recent searches.\n")
    else:
        print("Recent Searches:\n")
        for i, q in enumerate(search_history, 1):
            print(f"{i}. {q}")
        print()
    choice = input("Clear history? (y/n): ").lower()
    if choice == "y":
        search_history.clear()
        print("History cleared!\n")
    input("Press Enter to go back...")

def help_menu():
    clear()
    print("""Commands:
search — find verses
verse_of_the_day — show a random verse
bookmark — view saved verses
history — view your search history
help — show all commands
exit — quit the app
""")
    input("Press Enter to go back...")

# --- Main Program ---
def main():
    show_logo()
    while True:
        main_menu()
        choice = input("Enter choice: ").strip()
        if choice in ["1", "search"]:
            search_verse()
        elif choice in ["2", "verse_of_the_day"]:
            verse_of_the_day()
        elif choice in ["3", "bookmarks"]:
            view_bookmarks()
        elif choice in ["4", "history"]:
            view_history()
        elif choice in ["5", "help"]:
            help_menu()
        elif choice in ["0", "exit"]:
            print("Goodbye! God bless.")
            break
        else:
            print("Invalid option.\n")

if __name__ == "__main__":
    main()
