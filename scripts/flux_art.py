"""Generate painted (raster) illustrations with the free FLUX.1-schnell Hugging Face Space.

Usage: python scripts/flux_art.py episodes/math002/art.yaml
Free: runs on the Space's free ZeroGPU allowance; no paid API. Model licence: Apache-2.0.
"""
import shutil
import sys
from pathlib import Path

import yaml
from gradio_client import Client

spec = yaml.safe_load(Path(sys.argv[1]).read_text())
out = Path(spec["output"])
out.mkdir(parents=True, exist_ok=True)
client = Client("black-forest-labs/FLUX.1-schnell", verbose=False)
for name, job in spec["images"].items():
    dst = out / f"{name}_raw.webp"
    if dst.exists():
        continue
    res = client.predict(prompt=job["prompt"] + ", " + spec["style"], seed=job.get("seed", 11),
                         randomize_seed=False, width=job.get("w", 1024), height=job.get("h", 1024),
                         num_inference_steps=4, api_name="/infer")
    shutil.copy(res[0] if isinstance(res, (list, tuple)) else res, dst)
    print("made", dst)
