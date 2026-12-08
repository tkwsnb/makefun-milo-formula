from pathlib import Path

LOCKS_SECTION = (
    "MILO ANIMATION FORMULA. CHARACTER LOCK: Milo the orange cat \u2014 one model sheet "
    "(front, side, back, green scarf, amber eyes), seed 42, same reference image in "
    "every scene prompt, palette: rainy blue-grey streets, warm lantern amber. SOUND "
    "LOCK: one soft piano motif, rain ambience, Milo's bell; generate all voice and "
    "music first, cut visuals to audio. QUALITY LOCK: 16:9, 24fps, same negative "
    "prompt (blurry, extra limbs, warped faces), same sampler."
)

WORKFLOW_SECTION = (
    "WORKFLOW: 1) lock the sheet and seed. 2) storyboard 6 scenes from the first rainy "
    "street to the lantern's glow. 3) render each with the reference image. 4) edit to "
    "the audio, grade once. TOOLS: Flux for frames, Kling for motion, ElevenLabs for "
    "voice, CapCut for edit. Same seed, sheet and voice every scene \u2014 Milo never changes."
)

ENTRY = " ".join((LOCKS_SECTION, WORKFLOW_SECTION))

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
