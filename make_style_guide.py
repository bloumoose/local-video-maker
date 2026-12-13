import json
import urllib.request
from pathlib import Path

MODEL = "llama3.2"
OLLAMA_URL = "http://localhost:11434/api/chat"

PROJECT_ROOT = Path(__file__).resolve().parent
story_folder = PROJECT_ROOT / "story_generation" / "examples" / "stories"
output_file = PROJECT_ROOT / "story_generation" / "story_style_guide.txt"

stories = [
    file.read_text(encoding="utf-8")
    for file in sorted(story_folder.glob("*.txt"))
    if file.is_file()
]

if not stories:
    raise SystemExit("No example stories found in story_generation/examples/stories/.")

examples = "\n\n--- NEXT EXAMPLE ---\n\n".join(stories)

prompt = f"""
Analyse these example stories and create a reusable WRITING-STYLE GUIDE.

CRITICAL: Analyse HOW the stories are written, NOT WHAT HAPPENS IN THEM.

Extract only general writing techniques, including:

1. Opening hooks and how they grab attention.
2. Natural first-person narration.
3. Sentence length, vocabulary and conversational tone.
4. Pacing and how information is revealed.
5. How ordinary situations become interesting.
6. How humour, absurdity or suspense are built.
7. How characters and dialogue are presented.
8. How stories maintain curiosity.
9. How twists and endings are made memorable.
10. How to keep the story engaging throughout.

STRICT RULES:
- Do not retell any example story.
- Do not mention its specific characters, objects, locations or events.
- Do not describe or reproduce its plot.
- Do not recommend reusing its central premise or twist.
- Do not include recognisable phrases from the examples.
- Do not turn the examples into story templates.
- Focus on techniques that can be used in completely different stories.
- Make the guide useful for both comedy and serious stories.
- Comedy should be silly, entertaining and naturally funny, not just random jokes.

Write the result as clear instructions for another AI that will generate original stories.

EXAMPLE STORIES:

{examples}
"""

payload = {
    "model": MODEL,
    "messages": [
        {
            "role": "system",
            "content": (
                "You are an expert storytelling editor. "
                "You analyse writing techniques without copying plots."
            ),
        },
        {"role": "user", "content": prompt},
    ],
    "stream": False,
    "options": {
        "temperature": 0.3,
        "num_predict": 1200,
    },
}

request = urllib.request.Request(
    OLLAMA_URL,
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
)

print("Analysing example stories...")

with urllib.request.urlopen(request, timeout=600) as response:
    result = json.loads(response.read().decode("utf-8"))

guide = result["message"]["content"].strip()

if len(guide) < 300:
    raise SystemExit("The generated guide looks too short. Nothing was saved.")

output_file.write_text(guide + "\n", encoding="utf-8")

print(f"\nStyle guide saved to {output_file}")
print(f"Guide length: {len(guide.split())} words")
