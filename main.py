import os

ENTRY = """FORMULA: Lock first, generate second. 1) Character sheet: reference image, fixed description and seed, reused every scene. 2) Prompt: [character lock]+[action]+[setting]+[style lock]+[lighting]+[camera]. 3) Tools: image model (keyframes) → image-to-video → voice/SFX → editor. Settings: 9:16, 1080x1920, 24fps, 5s/scene, low-medium motion, one style: soft 3D storybook, warm rim light, no text. Sound lock: one voice per character (same voice ID/pitch), rain bed, gentle piano in one key, SFX on action.
MILO lock: 'Milo, small orange tabby cat, big green eyes, blue knitted scarf, seed 42, same reference.' S1: Milo walks in gentle rain, lantern unlit; soft rain, sparse piano. S2: lantern glows gold, rain sparkles; piano lifts, same warm meow. S3: Milo shares light with friends under an umbrella; rain softens, piano resolves.
Consistency: paste the lock unchanged—same seed/ref/style/voice/settings; change only action/light/camera. Reject drifted frames; regenerate from the last good keyframe."""

assert len(ENTRY) <= 1000, len(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
