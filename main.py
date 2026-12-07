"""Best AI Video Formula for Animation entry.

Writes one text to entry.txt in the output directory: a compact,
repeatable formula for AI animation video that holds one character,
one sound and one look across three scenes. It builds Milo the
orange cat and his three friends from approved keyframes, locks
them into a shared element with an end-frame chain, keeps one
voice per character with a bar-structured piano bed, checks every
frame against a fixed palette and keyframe gate before finishing,
and changes only the action, light and camera between scenes, so
another creator can rerun it tomorrow and get the same cat, the
same rain and the same glow.
"""

import os

FORMULA = 'SHEET front/3-4/side/back+3 friends,no new face. CHAR:Milo,small orange tabby,3 stripes,big green eyes,blue knit scarf knot-left.\nTPL:[CHAR][ACTION][LIGHT][CAM]rain,Pixar3D,fur#FF8C42 scarf#2E5EAA gold#FFD166,1080x1920,24fps,5s neg:morph,limbs,flicker,text\nFLOW 1 ComfyUI SDXL K0-K3 IPAdapter.85 ControlNet.6 CFG6.5 30st seed42 ref/scene;approve,reject drift first 2 Kling3.0 Element Milo+3 first=Kn>last=Kn+1 motion3/10 3 ElevenLabs stab.60 sim.85 same ID,1 voice/char;meow 1file-12dB never regen 4 Suno piano 72BPM b1-4,S2 chime b5,S3 full;rain-18/cuts\nS1 walk alone,lantern unlit 6500K/dolly-in,meow,nose-lantern. S2 0:02 gold-lit 3200K,rain>sparkles/close-up,chime+swell>umbrella. S3 share light 3800K/medium,big umbrella,3 soft voices\n5 QC:eyes,stripes,knot-left,4paws,unlit>lit>shared,palette/frame,no text;fail=reroll still seed+1 max3,1 var,never drifted frame. 6 Resolve 12f fade,duck-6dB,H.264 BT.709,-14LUFS,1 LUT. Carry seed/ref/Element/voice/motif/LUT/workflow.json;vary ACT+LIGHT+CAM'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
