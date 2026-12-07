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

FORMULA = "SHEETS front/3-4/side/back. CHAR 'Milo,small orange tabby,big green eyes,blue knit scarf knot-left'.\nTEMPLATE:[CHAR],[ACTION],gentle rain,[LIGHT],[CAM],Pixar-style 3D,soft warm 3200K,fur#FF8C42 scarf#2E5EAA gold#FFD166,9:16 1080x1920,24fps,5s +MJ ref/scene --cref --cw 100 --seed 421337 --no text\n1still 2 Kling3.0 same Element,S1end=S2start,S2end=S3start,MOTION 3/10,1 action 3 CapCut H.264 BT.709,-14LUFS\nSOUND ElevenLabs MiloWarm stab.60 sim.85,same ID,meow-12dB,1 voice each,rain_loop-18dB,sparkle_chime.Suno LanternTheme piano 72BPM C-maj 8-bar,reuse file\nS1 walk alone,lantern unlit/grey-blue/dolly-in,rain-18dB,meow,end nose-lantern.S2 lantern lit,rain>sparkles/warm gold/close-up,chime+swell,to umbrella.S3 share light,3 friends+Elements,silent,big umbrella/warm pool/medium,piano-14dB\nQC:green eyes,knot-left,4 paws,lantern unlit>lit>shared,umbrella+friends,frame match,levels,voice,palette,no text/flicker;fail=rerun 1 variable.Carry Element/seed/motif+settings.json;vary ACTION+LIGHT+CAM"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
