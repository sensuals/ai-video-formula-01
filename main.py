"""Best AI Video Formula for Animation entry.

Writes one text to entry.txt in the output directory: a compact,
repeatable formula for AI animation video that holds one character,
one sound and one look across three scenes. The formula locks Milo
the orange cat with a four-view character sheet, a verbatim
character string and a fixed seed, carries the sheet into a Kling
Element and every scene, chains each scene's end frame into the
next scene's start frame, keeps one voice, named sound effects and
one piano motif across the story, checks colour against a fixed
palette, and changes only the action, light and camera between
scenes, so another creator can rerun it tomorrow and get the same
cat, the same rain and the same glow.
"""

import os

FORMULA = "CHAR SHEET front/3-4/side/back. CHAR verbatim 'Milo,small orange tabby,big green eyes,blue knitted scarf knot-left'.\nTEMPLATE: '[CHAR],[ACTION],gentle rain,[LIGHT],[CAM],Pixar-style 3D,warm light 3200K,palette #FF8C42/#2E5EAA/#FFD166,9:16 1080x1920,24fps,5s,motion 3/10' +ref MJ --cref --cw 100 --seed 421337 --no text,limbs,face change.\nCHAIN: MJ>Kling 3.0 Element ID=sheet,Start/End,end=start; 1 action; export BT.709,-14 LUFS.\nSOUND: ElevenLabs MiloWarm (stab .60,sim .85), same ID,meow -12dB,1 voice each. SFX rain_loop -18dB,sparkle_chime. Suno LanternTheme piano 72BPM C-maj 8-bar,reuse file.\nS1 walk alone,lantern unlit/grey-blue/dolly-in,rain,meow,end nose-lantern. S2 lantern lights warm gold,rain>sparkles/gold/close-up,chime+swell,to umbrella. S3 shares light,friends+refs,silent,big umbrella/warm pool/medium,piano full.\nQC green eyes,knot-left,4 paws,lantern,palette,no text/flicker; fail=rerun 1 variable. Carry Element/seed/CHAR/voice/SFX/motif/settings.json; vary ACTION+LIGHT+CAM"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
