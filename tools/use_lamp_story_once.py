import json
from pathlib import Path

story = {
    "id": "lamp_story_once",
    "title": "I lived ten years of another life while unconscious",
    "selftext": (
        "During my last semester at college, I was involved in an incident "
        "with a much larger football player. While I was unconscious, I "
        "experienced what felt like an entirely different life. "
        "I met a wonderful woman and spent months trying to win her heart. "
        "We eventually married and had two children, a daughter and a son. "
        "I had a good job and loved being a father. Every morning, I would "
        "visit my son's room before work. It all felt completely real. "
        "Then one day, I noticed something wrong with the lamp in our living "
        "room. Its perspective looked impossible, almost as if its dimensions "
        "were inverted. I couldn't stop staring at it. I stayed awake for "
        "days, barely eating or drinking, convinced something was wrong. "
        "Eventually, I realised the truth. The lamp wasn't real. Neither was "
        "the house, my wife, or my children. Ten years of my life had never "
        "happened. The lamp seemed to fill my entire vision. I heard strange "
        "sounds and became aware of intense pain. Then I opened my eyes. "
        "I was back on the pavement, surrounded by strangers. A police "
        "officer took me to hospital. The life I had loved was gone. "
        "For years, I struggled with the loss of a wife and children who "
        "had only existed in that experience. Sometimes I still catch a "
        "glimpse of my son, forever five years old, just out of the corner "
        "of my eye."
    ),
    "comments": [
        {
            "id": "lamp_comment_1",
            "author": "commenter1",
            "body": "The strangest part was how real the ten years felt."
        },
        {
            "id": "lamp_comment_2",
            "author": "commenter2",
            "body": "That ending about his son is heartbreaking."
        }
    ]
}

fixture = Path(__file__).resolve().parents[1] / "tests" / "fixtures" / "fake_thread.json"
fixture.parent.mkdir(parents=True, exist_ok=True)

fixture.write_text(
    json.dumps(story, indent=2),
    encoding="utf-8"
)

print("Lamp story loaded as a one-off.")
print("Your normal story generator has not been changed.")
