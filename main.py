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

FORMULA = "SHEETS front/3-4/side/back+3 friends(no new faces). CHAR 'Milo,small orange tabby,big green eyes,blue knit scarf knot-left'.\nTPL:[CHAR],[ACTION],rain,[LIGHT],[CAM],Pixar 3D,warm 3200K,fur#FF8C42 scarf#2E5EAA gold#FFD166,9:16 1080x1920,24fps,5s +ref/scene --cref --cw 100 --seed 421337 --no text\nFLOW 1 approve K0-K3 stills,reject drift 2 Kling3.0 Element Milo+friends,Kn>Kn+1,motion3/10,1 action 3 sound 4 QC 5 H.264 BT.709,-14LUFS\nSOUND ElevenLabs MiloWarm stab.60 sim.85,same ID,1 voice/char;meow 1 file-12dB,rain_loop-18dB across cuts;Suno piano 72BPM C-maj S1 bars1-4,S2 +chime bar5,S3 full;never regen\nS1 walk alone,lantern unlit/grey-blue/dolly-in,meow,end nose-lantern. S2 lantern lit,rain>sparkles/gold/close-up,chime+swell,to umbrella. S3 share light,3 friends soft voice each,big umbrella/medium\nQC:green eyes,knot-left,4 paws,lantern unlit>lit>shared,umbrella,frame match,palette,no text/flicker;fail=rerun 1 variable.Carry Element/seed/voice/motif+settings.json;vary ACTION+LIGHT+CAM"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
