# Project rules

## Never use paid services
The owner has said: **never use paid things.** This applies to every task in this project.

- Do not call paid APIs or paid tools, even cheap ones, and do not offer them as an option.
  This includes Composio instant/paid tools (fal.ai, ElevenLabs, Gemini image, GetAnyAPI
  searches), Runway credits, and any other per-call billing.
- Use only free options:
  - Animation: the free Wan 2.2 Hugging Face Space (`scripts/wan_batch.py`; it has a small daily
    ZeroGPU allowance, so if it runs out, wait for the reset) and the free CPU live-motion step
    (`python -m studio livemotion`, cut-outs via BiRefNet-lite, MIT licence).
  - Voice: Kokoro on the CPU (`python -m studio voice`).
  - Pictures: painted illustrations generated on the CPU (`scripts/local_art.py`, DreamShaper 8,
    CreativeML OpenRAIL-M + LCM-LoRA), the owner's own art in `brand/`, or existing backgrounds.
- If something truly can't be done for free, say so plainly and stop. Don't propose a paid
  workaround.
- Nothing may require the owner to download or install anything on their phone (no apps, no
  local tools). Everything runs in this cloud workspace, and the owner only receives finished files
  or browser links.
- Use only commercially licensed models (EduCrew is a business), e.g. no non-commercial
  licences such as RMBG-1.4.

## Style rules from the owner
- No vector/flat drawn illustrations. Use painted (raster) illustrations, like the animal backgrounds.
- Give complete information. State the conditions a fact depends on, and the honest odds and limits
  ("half info is a disguise").
- Make videos lively (motion in every scene). Use the host stickers sparingly.
- Every video ends with the EduCrew brand promotion (series/style.yaml → brand.promo).
