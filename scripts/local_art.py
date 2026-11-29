"""Painted illustrations generated locally on the CPU, free, with no account or token.

Model: DreamShaper 8 (CreativeML OpenRAIL-M, commercial use allowed) + LCM-LoRA (OpenRAIL++)
for 6-step generation. Usage: python scripts/local_art.py episodes/math002/art.yaml
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
import torch
import yaml
from diffusers import LCMScheduler, StableDiffusionPipeline

spec = yaml.safe_load(Path(sys.argv[1]).read_text())
only = set(sys.argv[2:])
out = Path(spec["output"])
out.mkdir(parents=True, exist_ok=True)
torch.set_num_threads(os.cpu_count() or 4)
pipe = StableDiffusionPipeline.from_pretrained("Lykon/dreamshaper-8", torch_dtype=torch.float32,
                                               safety_checker=None, requires_safety_checker=False)
pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)
pipe.load_lora_weights("latent-consistency/lcm-lora-sdv1-5")
pipe.fuse_lora()
neg = spec.get("negative", "")
for name, job in spec["images"].items():
    if only and name not in only:
        continue
    dst = out / f"{name}_raw.png"
    if dst.exists() and not only:
        continue
    w, h = job.get("w", 512), job.get("h", 512)
    g = torch.Generator().manual_seed(job.get("seed", 11))
    img = pipe(job["prompt"] + ", " + spec["style"], negative_prompt=neg, num_inference_steps=6,
               guidance_scale=1.5, width=w, height=h, generator=g).images[0]
    img.save(dst)
    print("made", dst, flush=True)
