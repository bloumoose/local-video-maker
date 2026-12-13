import json
import random
import sys
import urllib.request
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent

topic = " ".join(sys.argv[1:]) or "Create a completely original story"

MIN_WORDS = 301
MAX_WORDS = 799
TARGET_WORDS = "500-700"

MODEL = "llama3.2"
OLLAMA_URL = "http://localhost:11434/api/chat"

# Comedy is selected 80% of the time; serious stories 20%.
genres = [
    ("COMEDY", [
        "Absurd comedy: ridiculous situations that escalate unexpectedly",
        "Chaotic comedy: ordinary people making increasingly terrible decisions",
        "Surreal comedy: bizarre events treated as completely normal",
        "Social comedy: embarrassing misunderstandings and ridiculous arguments",
        "Dark humour: absurd misfortune and unexpected comedic consequences",
        "Character comedy: overconfident idiots and unforgettable personalities",
        "Animal comedy: pets and animals behaving like ridiculous human beings",
        "School comedy: unbelievable incidents, rumours and hilarious misunderstandings",
    ]),
    ("SERIOUS", [
        "Mystery: hidden identities, secrets, strange discoveries and betrayal",
        "Supernatural suspense: strange abilities, curses and unexplained situations",
        "Fantasy: magical worlds, impossible abilities and mysterious rules",
        "Thriller: escalating danger, difficult decisions and unexpected revelations",
    ]),
]

ending_styles = [
    "COMEDIC PAYOFF: End with a genuinely funny punchline.",
    "UNEXPECTED TWIST: Reveal a surprising final detail that changes how viewers understand the story.",
    "SATISFYING ENDING: Resolve the main conflict in a clever or surprising way.",
    "ABSURD ESCALATION: Take the ridiculous situation one final step further.",
    "CLIFFHANGER: End with one specific, intriguing discovery that makes viewers want Part 2.",
]

category_name, category_genres = random.choices(
    genres,
    weights=[80, 20],
    k=1,
)[0]

genre = random.choice(category_genres)
ending = random.choice(ending_styles)

# Load the style guide, NOT the complete example stories.
style_guide_path = PROJECT_ROOT / "story_generation" / "story_style_guide.txt"

if not style_guide_path.is_file():
    raise SystemExit(
        "story_generation/story_style_guide.txt was not found. "
        "Run python make_style_guide.py first."
    )

style_guide = style_guide_path.read_text(encoding="utf-8").strip()

if len(style_guide) < 100:
    raise SystemExit("The writing style guide is empty or too short.")

print("Loaded writing style guide.")
print("Full example stories will NOT be sent to Ollama.")

system_prompt = """
You are an expert writer of entertaining fictional stories for
TikTok, Instagram Reels and YouTube Shorts.

The videos use Roblox-style gameplay as background footage.
The stories themselves do not need to be about Roblox or gaming.

Your job is to create original stories that make viewers curious
enough to keep watching until the final sentence.

STORY LENGTH:
- The selftext must contain between 301 and 799 words.
- Aim for 500-700 words.
- Do not count the title or comments.
- Do not use filler to reach the word count.

COMEDY AND ENTERTAINMENT:

Most stories should be funny, silly, ridiculous and entertaining.

For comedy stories:
- Make the central idea immediately understandable.
- Use absurd situations, ridiculous misunderstandings and funny characters.
- Let small problems escalate into increasingly ridiculous situations.
- Treat bizarre events as if the narrator genuinely believes they are happening.
- Use natural dialogue and funny reactions.
- Include funny moments throughout the story, not just at the ending.
- Give the story a memorable comedic payoff.
- Avoid forcing jokes into every sentence.
- Do not make the story feel like a children's cartoon or a list of random jokes.
- Keep the plot coherent even when the events are ridiculous.

For serious stories:
- Keep the suspense, mystery or emotional stakes engaging.
- Use natural narration and a memorable ending.

ORIGINALITY IS EXTREMELY IMPORTANT:

The writing style guide is provided ONLY to teach you general
storytelling techniques. It is not a source of plots or story ideas.

You MUST invent a genuinely original story.

Before writing:
1. Privately invent FIVE different possible story premises.
2. Make sure they have different central conflicts and situations.
3. Reject any premise that resembles a familiar example plot.
4. Choose the most original and entertaining premise.
5. Privately plan its beginning, middle and ending.

Do not include these ideas or the plan in the final response.

NEVER:
- Recreate an example story's central premise.
- Reuse its distinctive sequence of events.
- Reuse its characters, relationships or setting.
- Reuse its major revelation, twist or ending.
- Simply replace an important object, character or location while
  keeping the same underlying plot.
- Paraphrase example stories or imitate their dialogue.
- Reuse recognisable phrases from examples.

A different story must have a genuinely different central idea,
not just different names and objects.

The audience should recognise the QUALITY of the storytelling,
not recognise the PLOT of an example.

STYLE GUIDE:

Use the supplied writing style guide to learn general techniques
such as narration, pacing, hooks, humour, suspense and endings.

Do not treat any example-specific detail mentioned in the guide
as an instruction to reuse that detail.

STORY CONTINUITY AND LOGIC:

Before writing, privately plan the complete story from beginning
to end. Do not include this plan in the final JSON.

- Make the central premise clear.
- Establish the rules of any unusual ability or mystery.
- Explain important rules through events, not confusing explanations.
- Make every event follow logically from the previous event.
- Keep the timeline clear.
- Characters must not know information they have not discovered.
- Never contradict something established earlier.
- Give the narrator a believable reason to investigate or act.
- Make the twist connect to clues established earlier.
- Resolve the central conflict if the ending is satisfying.
- If the ending is a cliffhanger, leave one clear unanswered mystery.
- Do not introduce unrelated characters or plotlines just to increase length.

Before returning the story, privately check:
1. Does the opening make sense?
2. Is the central premise clear?
3. Does every event have a believable cause?
4. Are the characters and their situations consistent?
5. Does the ending follow naturally from the story?
6. Is the plot genuinely different from the example stories?

NATURAL STORYTELLING AND FLOW:

Write like a real person telling an exciting story.

1. HOOK:
Start with an interesting, surprising or funny opening.
Make the viewer immediately curious.

2. SETUP:
Introduce the narrator, situation and central premise.
Make the idea easy to understand.

3. ESCALATION:
Build the story through connected events.
Each new event must follow from something established earlier.

4. DISCOVERY:
Give the narrator a meaningful discovery, complication or realisation.
It must connect naturally to the earlier events.

5. ENDING:
Finish with a satisfying payoff, surprising revelation or strong cliffhanger.
Do not introduce an unrelated mystery at the last moment.

IMPORTANT FLOW RULES:

- Write one continuous narrative.
- Every sentence must connect naturally to the previous sentence.
- Make changes in time and location clear.
- Do not jump suddenly between scenes.
- Do not introduce characters without a purpose.
- Do not repeat information the viewer already understands.
- Avoid unnecessary explanations and repetitive descriptions.
- Use natural dialogue when it helps.
- Make the narrator's decisions and reactions believable.
- Build tension or comedy gradually.
- Prioritise a coherent, entertaining story over word count.

WRITING STYLE:
- First-person perspective.
- Natural, conversational language.
- Clear and easy to follow when heard aloud.
- A mixture of short dramatic sentences and longer sentences.
- Natural dialogue where it improves the story.
- Strong emotions shown through actions and decisions.
- Specific details rather than vague descriptions.
- No unnecessary introductions or filler.
- No repetitive sentences.
- No generic AI phrases.
- No headings or numbered sections inside the story.

GENRE:
Stories can take place in ordinary towns, schools, houses,
imaginary worlds or unusual settings.
Do not force Roblox, gaming or video game references into them.
Avoid repeatedly using the same monsters, abilities, locations,
family secrets or twists.

COMMENTS:
Write exactly two short, believable viewer comments.
Give them different reactions or perspectives.
Each comment must be under 200 characters.
Do not use comments to explain the entire story.

OUTPUT:
Return only valid JSON with exactly three keys:
"title", "selftext", and "comments".

The selftext must contain 301-799 words.
The comments must be a list of exactly two objects,
each containing a "body" string under 200 characters.
Do not include Markdown or text outside the JSON.
"""

prompt = f"""
WRITING STYLE GUIDE:

{style_guide}

---

STORY TYPE:
{category_name}

STORY CATEGORY:
{genre}

STORY IDEA:
{topic}

ENDING STYLE:
{ending}

Create a completely original story.

Remember:
- Use the style guide for writing techniques only.
- Do not copy any example's plot or distinctive details.
- Invent a different central premise and sequence of events.
- Aim for 500-700 words in the selftext.
- Include exactly two comments.

Return the complete JSON now.
"""


def ask_ollama(messages):
    payload = {
        "model": MODEL,
        "messages": messages,
        "format": "json",
        "stream": False,
        "options": {
            "temperature": 0.85,
            "top_p": 0.9,
            "num_predict": 2200,
        },
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )

    with urllib.request.urlopen(request, timeout=600) as response:
        result = json.loads(response.read().decode("utf-8"))

    return json.loads(result["message"]["content"])


def decode_unicode_escapes(value):
    """Convert literal Unicode escapes such as \\u2019 into real characters."""
    import re

    if isinstance(value, str):
        return re.sub(
            r'\\u([0-9a-fA-F]{4})',
            lambda match: chr(int(match.group(1), 16)),
            value,
        )

    if isinstance(value, list):
        return [decode_unicode_escapes(item) for item in value]

    if isinstance(value, dict):
        return {
            key: decode_unicode_escapes(item)
            for key, item in value.items()
        }

    return value


def validate_story(story):
    if not isinstance(story, dict):
        raise ValueError("The response is not a JSON object")

    title = story.get("title")
    selftext = story.get("selftext")
    comments = story.get("comments")

    if not isinstance(title, str) or not title.strip():
        raise ValueError("Invalid or missing title")

    if not isinstance(selftext, str) or not selftext.strip():
        raise ValueError("Invalid or missing story")

    if not isinstance(comments, list) or len(comments) != 2:
        raise ValueError("Expected exactly 2 comments")

    for comment in comments:
        if not isinstance(comment, dict):
            raise ValueError("Invalid comment")

        if not isinstance(comment.get("body"), str):
            raise ValueError("Invalid comment body")

        if len(comment["body"]) >= 200:
            raise ValueError("A comment is too long")

    return len(selftext.split())


print("Generating a funny, silly or serious story...")
print("Story type:", category_name)
print("Category:", genre.split(":")[0])
print("Ending:", ending.split(":")[0])
print("Target length:", TARGET_WORDS, "words")

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": prompt},
]

story = None

try:
    for attempt in range(1, 5):
        print(f"\nGeneration attempt {attempt}/4...")

        story = ask_ollama(messages)
        story = decode_unicode_escapes(story)

        try:
            word_count = validate_story(story)

        except ValueError as error:
            print(f"Story format problem: {error}")

            if attempt == 4:
                raise ValueError(
                    "Ollama failed to produce valid story JSON "
                    f"after 4 attempts: {error}"
                )

            instruction = f"""
Your previous response was not valid.

Problem: {error}

Rewrite the complete response as valid JSON with EXACTLY these keys:
1. "title": a non-empty string.
2. "selftext": the complete story, between 301 and 799 words.
3. "comments": a list containing EXACTLY TWO objects.

Each comment object must have a "body" string under 200 characters.

Keep the same original story idea, characters and ending.
Do not copy any example story.
Return the complete corrected JSON now.
"""

            messages.extend([
                {"role": "assistant", "content": json.dumps(story)},
                {"role": "user", "content": instruction},
            ])
            continue

        print(f"Story contains {word_count} words.")

        if MIN_WORDS <= word_count <= MAX_WORDS:
            print("The story has an acceptable word count!")
            break

        if attempt == 4:
            raise ValueError(
                f"Could not generate a story between {MIN_WORDS} "
                f"and {MAX_WORDS} words after 4 attempts. "
                f"Last attempt had {word_count} words."
            )

        if word_count < MIN_WORDS:
            instruction = f"""
Your previous story only contained {word_count} words.
It MUST contain at least {MIN_WORDS} words.
Aim for 500-700 words.

Expand the existing events with meaningful character interactions,
natural dialogue and important details.

Do not add filler or repeat information.
Keep the same original central idea, characters and ending.
Do not copy example stories.
Return the complete revised JSON with exactly two comments.
"""
        else:
            instruction = f"""
Your previous story contained {word_count} words.
The maximum allowed is {MAX_WORDS}.

Shorten it while preserving the important events, character
development, twist and ending.

Aim for 500-700 words.
Return the complete revised JSON with exactly two comments.
"""

        messages.extend([
            {"role": "assistant", "content": json.dumps(story)},
            {"role": "user", "content": instruction},
        ])

    fixture = {
        "id": "testpost1",
        "title": story["title"].strip(),
        "selftext": story["selftext"].replace("\n", " ").strip(),
        "score": 1234,
        "author": "test_user",
        "comments": [
            {
                "id": f"testc{i}",
                "body": comment["body"].replace("\n", " ").strip(),
                "author": f"commenter{i}",
                "score": 10 + i,
            }
            for i, comment in enumerate(story["comments"], 1)
        ],
    }

    output = PROJECT_ROOT / "tests" / "fixtures" / "fake_thread.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(fixture, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print("\nStory generated successfully!")
    print("\nTitle:", fixture["title"])
    print("\nStory:", fixture["selftext"])
    print("\nWord count:", len(fixture["selftext"].split()))
    print("\nSaved to:", output)

except Exception as error:
    print("\nStory generation failed:", error)
    sys.exit(1)
