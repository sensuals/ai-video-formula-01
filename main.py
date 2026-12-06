"""Best AI Video Formula for Animation entry.

Writes one text to entry.txt in the output directory: a compact,
repeatable formula for AI animation video that holds one character,
one sound and one look across three scenes. The formula locks Milo
the orange cat with a character sheet, a verbatim character string
and a fixed seed, carries a reference image into every scene, chains
each scene's last frame into the next scene's first frame, keeps one
voice and one piano motif across the story, and changes only the
action and light between scenes, so another creator can rerun it
tomorrow and get the same cat, the same rain and the same glow.
"""

import os

FORMULA = "LOCK ONCE: Milo turnaround sheet (front/side/back); best still=REF.png. CHAR (verbatim): 'Milo, small orange tabby, big green eyes, blue knitted scarf'. Seed 421337.\nTEMPLATE: '[CHAR], [ACTION], gentle rain, [LIGHT], Pixar-style 3D, soft warm lighting, 9:16 1080x1920, 24fps, slow dolly, smooth motion, no text' +REF.png.\nCHAIN: Midjourney sheet > Runway Gen-4 References=REF.png, motion 3/10; S1 last frame=S2 first, S2 last=S3 first. Drift in scarf/eyes: reject, rerun same seed, ref weight up.\nSOUND: ElevenLabs 'MiloWarm' (stability 60, similarity 85): same voice every meow, one per character. SFX: rain_soft_loop, sparkle_chime. Music: Suno 'LanternTheme' gentle piano 72 BPM, same prompt, -14 LUFS.\nS1 'walks alone, lantern unlit' / 'grey-blue dusk'. S2 'lantern lights warm gold, rain to sparkles' / 'gold glow on wet fur'. S3 'shares light with friends under one big umbrella' / 'warm pool of light'.\nCARRY-OVER: REF+seed+CHAR+voice+SFX+motif+style identical S1-S3; only ACTION+LIGHT change."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
