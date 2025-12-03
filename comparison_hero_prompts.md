# Side-by-Side Comparison Image
## The Hero Shot: Two Manuals on a Table

This is the final comparison image showing both completed manuals side by side, highlighting the key differences.

---

## Hero Comparison Prompt

```
Product photography style image showing two LEGO instruction manual booklets lying side by side on a clean wooden desk surface, photographed from above at a slight angle.

LEFT SIDE - SHOPIFY MANUAL (thinner):
- LEGO-style instruction booklet, approximately 10-12 pages thick
- Green and white cover with "SHOPIFY DIGITAL STORE" title
- Clean, professional, thinner
- BUT: A separate smaller box/booklet sitting next to it labeled "DIGITAL DOWNLOADS EXPANSION - REQUIRED"
- This second piece is clearly separate but necessary
- Small sticky note on the expansion: "Don't forget!"

RIGHT SIDE - WOOCOMMERCE MANUAL (thicker):
- LEGO-style instruction booklet, approximately 14-16 pages thick
- Purple and white cover with "WOOCOMMERCE DIGITAL STORE" title
- Noticeably thicker than Shopify manual
- BUT: Completely self-contained, no extra boxes or expansions
- Badge on cover: "EVERYTHING INCLUDED"
- No additional pieces or boxes nearby

BETWEEN THE MANUALS - COMPARISON INDICATORS:
- Small cards or labels showing key differences:
  - Page count: "10 pages" vs "14 pages"
  - Build time: "4-6 hrs" vs "6-10 hrs"
  - Annual cost: "$475/yr" vs "$200/yr"
  - Expansion packs: "1 required" vs "None needed"

TABLE SURFACE AND CONTEXT:
- Clean light wooden desk surface
- Soft natural lighting from top-left
- Perhaps a cup of coffee partially visible at edge (cozy working context)
- Maybe a laptop edge visible (someone about to start building)
- Clean, professional, editorial product photography feel

VISUAL STORY:
The immediate impression should be:
- Shopify: Faster/simpler BUT requires expansion pack
- WooCommerce: More to read BUT complete in one box

The Shopify expansion box is THE key visual element - it tells the whole story.

Style: Clean editorial product photography. The two manuals as actual physical objects on a real desk. Professional enough for executive presentation. The contrast should be immediately clear at a glance without reading any text.
```

---

## Alternative: Animated/Exploded Comparison

```
Split-screen comparison illustration showing both store build processes side by side, LEGO instruction manual style.

LEFT HALF - SHOPIFY BUILD:
- Vertical stack showing the build layers from bottom to top:
  - Green Shopify baseplate (platform included)
  - Theme roof snapping on easily
  - Products being added
  - THEN: A gap/pause with dotted line
  - Separate "DIGITAL DOWNLOADS" module being brought in from outside the frame
  - Finally complete
- Total visual steps: ~10
- Time indicator: "4-6 hours"
- Note at bottom: "Expansion required"

RIGHT HALF - WOOCOMMERCE BUILD:
- Vertical stack showing the build layers from bottom to top:
  - Grey hosting baseplate (you provide)
  - Blue WordPress layer
  - Purple WooCommerce layer (with digital downloads built-in, highlighted)
  - Theme roof
  - Stripe connector
  - Additional config pieces (webhooks, taxes)
  - Complete build, all from one box
- Total visual steps: ~14
- Time indicator: "6-10 hours"
- Note at bottom: "All pieces included"

CENTER DIVIDER:
- "VS" in the middle
- Comparison stats listed vertically:
  - Steps: 10 vs 14
  - Time: 4-6hrs vs 6-10hrs  
  - Cost: $475/yr vs $200/yr
  - Digital Downloads: "App required" vs "Built-in"

Style: LEGO instruction manual split-screen comparison. Side-by-side journey showing both builds simultaneously. Clean white background, colorful pieces, clear visual comparison.
```

---

## Stats Summary Card Prompt

```
Clean infographic card comparing Shopify vs WooCommerce for digital product stores, LEGO aesthetic.

Two columns side by side:

SHOPIFY COLUMN (green):
- Logo/icon
- Build time: 4-6 hours ⏱️
- Manual pages: 10 📄
- Steps: 17
- Expansion packs required: 1 (Digital Downloads) ⚠️
- Payment processing: 2.9% + 30¢
- Third-party payment fee: +2% extra
- Est. annual cost: $475
- Technical complexity: ⭐⭐ (2/5)

WOOCOMMERCE COLUMN (purple):
- Logo/icon
- Build time: 6-10 hours ⏱️
- Manual pages: 14 📄
- Steps: 17
- Expansion packs required: 0 ✓
- Payment processing: 2.9% + 30¢
- Third-party payment fee: None
- Est. annual cost: $200
- Technical complexity: ⭐⭐⭐⭐ (4/5)

BOTTOM SUMMARY:
- Shopify: "Faster to build, but costs more and needs expansion"
- WooCommerce: "More complex, but cheaper and self-contained"

Style: Clean infographic card, LEGO-inspired design elements, easy to read at a glance, suitable for executive presentation slide.
```

---

## Filename Convention

- `comparison_hero_manuals.png` - The product photography shot
- `comparison_sidebyside_builds.png` - The split-screen build comparison
- `comparison_stats_card.png` - The infographic summary

---

## Generation Order Recommendation

1. Generate all Shopify manual pages first (10 pages)
2. Generate all WooCommerce manual pages (14 pages)
3. Generate comparison/hero images last
4. Use `continue_editing` to refine consistency across the set

---

## Python Runner Script

If you want to automate generation, here's a basic script structure:

```python
#!/usr/bin/env python3
"""
Runner script for generating LEGO manual images via Nano Banana MCP.
Run this with Claude Code or adapt for direct API use.
"""

import os
from pathlib import Path

# Create output directories
output_dir = Path("manual_images")
(output_dir / "shopify").mkdir(parents=True, exist_ok=True)
(output_dir / "woocommerce").mkdir(parents=True, exist_ok=True)
(output_dir / "comparison").mkdir(parents=True, exist_ok=True)

# Prompts would be loaded from the .md files and processed
# Each prompt generates one image
# Use nano-banana MCP tools:
#   - generate_image(prompt) for initial generation
#   - continue_editing(prompt) for refinements
#   - get_last_image_info() to check status

print("Ready to generate manual images!")
print("Use Claude Code with Nano Banana MCP to process the prompts.")
```

---

## Quick Reference: Key Visual Differentiators

| Element | Shopify | WooCommerce |
|---------|---------|-------------|
| **Cover color** | Green | Purple |
| **Manual thickness** | Thin (~10 pages) | Thick (~14 pages) |
| **Expansion packs** | 1 required (prominent!) | None (badge: "ALL INCLUDED") |
| **Complexity moments** | Payment choice (the trap) | Webhooks, Tax tables |
| **Foundation** | Included (green base) | You choose (grey base) |
| **Digital downloads** | Separate app | Built-in (highlighted) |
| **Overall vibe** | Fast but incomplete | Complete but complex |
