import random
from dataclasses import dataclass, field
from typing import List, Dict

@dataclass
class VocabularyWord:
    greek: str
    english: str
    mode: str  # 'recognition' or 'typing'

@dataclass
class Scene:
    name: str
    description: str
    words: List[VocabularyWord] = field(default_factory=list)

SCENES: List[Scene] = [
    Scene(
        name="Beach",
        description="You stroll along the sunny shore.",
        words=[
            VocabularyWord(greek="θάλασσα", english="sea", mode="recognition"),
            VocabularyWord(greek="ήλιος", english="sun", mode="typing"),
        ],
    ),
    Scene(
        name="Market",
        description="A busy market greets you with colorful stalls.",
        words=[
            VocabularyWord(greek="μήλο", english="apple", mode="recognition"),
            VocabularyWord(greek="ψωμί", english="bread", mode="typing"),
        ],
    ),
]

def check_answer(user_input: str, expected: str) -> bool:
    """Check if the user input matches the expected answer."""
    return user_input.strip().casefold() == expected.strip().casefold()

def recognition_options(word: VocabularyWord, scene: Scene) -> List[str]:
    """Return multiple choice options for a recognition word."""
    other_words = [w.english for w in scene.words if w != word]
    options = random.sample(other_words, min(3, len(other_words)))
    options.append(word.english)
    random.shuffle(options)
    return options

def play_scene(scene: Scene) -> int:
    """Play through a single scene and return the score obtained."""
    score = 0
    print(f"\nScene: {scene.name}\n{scene.description}\n")
    for word in scene.words:
        if word.mode == "recognition":
            options = recognition_options(word, scene)
            print(f"Recognize: {word.greek}")
            for idx, opt in enumerate(options, 1):
                print(f"{idx}. {opt}")
            choice = input("Choose the correct translation: ")
            try:
                selected = options[int(choice) - 1]
            except (ValueError, IndexError):
                selected = ""
            if check_answer(selected, word.english):
                print("Correct!\n")
                score += 1
            else:
                print(f"Nope, it was '{word.english}'.\n")
        elif word.mode == "typing":
            answer = input(f"Type the Greek word for '{word.english}': ")
            if check_answer(answer, word.greek):
                print("Correct!\n")
                score += 1
            else:
                print(f"Nope, it was '{word.greek}'.\n")
    return score

def play_game(scenes: List[Scene]) -> None:
    """Run the vocabulary practice game."""
    total_score = 0
    for scene in scenes:
        total_score += play_scene(scene)
    print(f"Game over! Your score: {total_score}")

if __name__ == "__main__":
    play_game(SCENES)
