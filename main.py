import os

ENTRY = """FORMULA: Lock first, generate second. 1) Character sheet: reference image, fixed description, fixed seed, reused every scene. 2) Prompt template: [character lock]+[action]+[setting]+[style lock]+[lighting]+[camera]. 3) Tools: image model (keyframes) → image-to-video (motion) → voice/SFX → editor. Settings: 9:16, 1080x1920, 24fps, 5s/scene, smooth low-medium motion, one style: Pixar-style 3D, soft warm lighting. Sound lock: one voice per character (same voice ID), rain bed, gentle piano, SFX on action.
MILO lock: 'Milo, small orange tabby cat, big green eyes, blue knitted scarf, seed 42, same reference image.' S1: Milo walks alone in gentle rain, lantern unlit; soft rain, sparse piano. S2: lantern glows warm gold, rain turns to sparkles; piano lifts, Milo's warm meow (same voice). S3: Milo shares light with friends under one big umbrella; rain softens, piano resolves.
Consistency: paste the lock unchanged—same seed/ref/style/settings each scene; only action/light change."""

assert len(ENTRY) <= 1000, len(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
