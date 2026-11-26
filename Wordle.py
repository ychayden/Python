import random

Word_dict = [
    "about", "above", "abuse", "actor", "acute", "admit", "adopt", "adult", "after", "again",
    "agent", "agree", "ahead", "alarm", "album", "alert", "alike", "alive", "allow", "alone",
    "along", "alter", "among", "anger", "angle", "angry", "apart", "apple", "apply", "arena",
    "argue", "arise", "array", "aside", "asset", "audio", "audit", "avoid", "awake", "award",
    "aware", "badly", "baker", "bases", "basic", "basis", "beach", "began", "begin", "begun",
    "being", "below", "bench", "birth", "black", "blame", "blank", "blast", "blind", "block",
    "blood", "board", "boost", "booth", "bound", "brain", "brand", "bread", "break", "breed",
    "brief", "bring", "broad", "broke", "brown", "build", "built", "buyer", "cable", "carry",
    "catch", "cause", "chain", "chair", "chart", "chase", "cheap", "check", "chest", "chief",
    "child", "chose", "civil", "claim", "class", "clean", "clear", "click", "climb", "clock",
    "close", "cloud", "coach", "coast", "could", "count", "court", "cover", "craft", "crash",
    "cream", "crime", "cross", "crowd", "crown", "curve", "cycle", "daily", "dance", "dated",
    "death", "debut", "delay", "depth", "doing", "doubt", "dozen", "draft", "drama", "drawn",
    "dream", "dress", "drill", "drink", "drive", "drove", "dying", "eager", "early", "earth",
    "eight", "elite", "empty", "enemy", "enjoy", "enter", "entry", "equal", "error", "event",
    "every", "exact", "exist", "extra", "faith", "false", "fault", "fiber", "field", "fifth",
    "fifty", "fight", "final", "first", "fixed", "flash", "fleet", "floor", "fluid", "focus",
    "force", "forth", "forty", "forum", "found", "frame", "frank", "fraud", "fresh", "front",
    "fruit", "fully", "funny", "giant", "given", "glass", "globe", "going", "grace", "grade",
    "grand", "grant", "grass", "grave", "great", "green", "gross", "group", "grown", "guard",
    "guess", "guest", "guide", "happy", "heart", "heavy", "hence", "horse", "hotel", "house",
    "human", "ideal", "image", "index", "inner", "input", "issue", "joint", "judge", "known",
    "label", "large", "laser", "later", "laugh", "layer", "learn", "lease", "least", "leave",
    "legal", "level", "light", "limit", "links", "lives", "local", "logic", "loose", "lower",
    "lucky", "lunch", "lying", "magic", "major", "maker", "march", "match", "maybe", "mayor",
    "meant", "media", "metal", "might", "minor", "minus", "mixed", "model", "money", "month",
    "moral", "motor", "mount", "mouse", "mouth", "movie", "music", "needs", "never", "newly",
    "night", "noise", "north", "noted", "novel", "nurse", "occur", "ocean", "offer", "often",
    "order", "other", "ought", "paint", "panel", "paper", "party", "peace", "phase", "phone",
    "photo", "piece", "pilot", "pitch", "place", "plain", "plane", "plant", "plate", "point",
    "pound", "power", "press", "price", "pride", "prime", "print", "prior", "prize", "proof",
    "proud", "prove", "queen", "quick", "quiet", "quite", "radio", "raise", "range", "rapid",
    "ratio", "reach", "ready", "refer", "right", "rival", "river", "rough", "round", "route",
    "royal", "rural", "scale", "scene", "scope", "score", "sense", "serve", "seven", "shall",
    "shape", "share", "sharp", "sheet", "shelf", "shell", "shift", "shine", "shirt", "shock",
    "shoot", "short", "shown", "sight", "since", "sixty", "sized", "skill", "sleep", "slide",
    "small", "smart", "smile", "smoke", "solid", "solve", "sorry", "sound", "south", "space",
    "spare", "speak", "speed", "spend", "spent", "split", "spoke", "sport", "staff", "stage",
    "stake", "stand", "start", "state", "steam", "steel", "stick", "still", "stock", "stone",
    "stood", "store", "storm", "story", "strip", "stuck", "study", "stuff", "style", "sugar",
    "suite", "super", "sweet", "table", "taken", "taste", "taxes", "teach", "teeth", "thank",
    "theft", "their", "theme", "there", "these", "thick", "thing", "think", "third", "those",
    "three", "threw", "throw", "tight", "times", "tired", "title", "today", "topic", "total",
    "touch", "tough", "tower", "track", "trade", "train", "treat", "trend", "trial", "tribe",
    "trick", "tried", "tries", "truck", "truly", "trust", "truth", "twice", "under", "union",
    "unity", "until", "upper", "upset", "urban", "usage", "usual", "valid", "value", "video",
    "virus", "visit", "vital", "voice", "waste", "watch", "water", "wheel", "where", "which",
    "while", "white", "whole", "whose", "woman", "women", "world", "worry", "worse", "worst",
    "worth", "would", "wound", "write", "wrong", "wrote", "years", "yield", "young", "youth"
]

def Main():
    guessed_char = {}
    guessed_wrong = {}
    hint = ["__"]* 5
    num = 5
    answer = random.choice(Word_dict).upper()
    print(answer)
    print("WORDLE".center(24, "="))
    print()
    while True:
        if num == 0:
            print("")
            print("You lose!")
            print(f"The answer: {answer}")
            break
        lives = ["♥︎"]* num
        print("")
        print("========================")
        print("lives: ", end = "")
        print("".join(lives))
        print()
        guess = input("Guess the words: ").upper()
        for chars in range(5):
            if guess[chars] == answer[chars]:
                hint[chars] = answer[chars]
            elif guess[chars] in answer:
                guessed_char[guess[chars]] = 1
            elif guess[chars] not in answer:
                guessed_wrong[guess[chars]] = 1
        print("")
        print("  ".join(hint))
        if "__" not in hint:
            print("")
            print("You Win!")
            break
        if len(guessed_char) > 0:
            print("")
            for x in guessed_char:
                print(x, end = " ")
            print(" is/are presented.")
            print("========================")
        elif len(guessed_wrong) > 0:
            print("")
            for x in guessed_wrong:
                print(x, end = " ")
            print(" is/are not presented.")
            print("========================")
        num -= 1

Main()
