import json
import re
import html
import runpy
from pathlib import Path

def clean_reddit_text(text):
    # Decode HTML entities
    text = html.unescape(text)

    # Remove invisible characters
    text = re.sub(r'[\u200b-\u200f\uFEFF]', '', text)

    # Remove Reddit escape sequences such as ^[E
    text = re.sub(r'\^\[[A-Za-z]', '', text)

    # Remove Markdown formatting
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    text = re.sub(r'(?<!\*)\*(?!\*)(.*?)\*(?!\*)', r'\1', text)
    text = re.sub(r'__(.*?)__', r'\1', text)
    text = re.sub(r'~~(.*?)~~', r'\1', text)

    # Remove Reddit quote markers
    text = re.sub(r'(?m)^\s*>\s?', '', text)

    # Clean spacing
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'\n{3,}', '\n\n', text)

    return text.strip()


print("\n=== REDDIT STORY VIDEO GENERATOR ===\n")

title = input("Enter the story title: ").strip()

print("\nPaste your Reddit story below.")
print("Type END on a new line when finished.\n")

lines = []

while True:
    try:
        line = input()
    except EOFError:
        break

    if line.strip() == "END":
        break

    lines.append(line)

story_text = clean_reddit_text("\n".join(lines))

if not story_text:
    raise SystemExit("No story was entered.")

story = {
    "id": "pasted_story",
    "title": title or "Reddit Story",
    "selftext": story_text,
    "comments": [
        {
            "id": "comment_1",
            "author": "commenter1",
            "body": "That story was unbelievable."
        },
        {
            "id": "comment_2",
            "author": "commenter2",
            "body": "I wasn't expecting that ending."
        }
    ]
}

fixture = Path("tests/fixtures/fake_thread.json")
fixture.parent.mkdir(parents=True, exist_ok=True)

fixture.write_text(
    json.dumps(story, indent=2, ensure_ascii=False),
    encoding="utf-8"
)

print("\nStory cleaned and loaded successfully!")
print("Starting video generation...\n")

runpy.run_path("run_fake.py", run_name="__main__")
