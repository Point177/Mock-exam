def analyze_sentence(sentence: str) -> dict:
    checkup = {}

    checkup["words"] = len(sentence.strip().split())
    checkup["longest"] = max(sentence.strip().split(), key=lambda word: len(word))
    checkup["ends_with_dot"] = sentence.endswith(".")
    
    return checkup

print(analyze_sentence("Python dasturi juda qulay va dasturchilarga yoqadi."))
# words=7 longest="dasturchilarga" ends_with_dot=True

print(analyze_sentence("Salom dunyo"))
# words=2 longest="Salom" ends_with_dot=False
