# LEGO Manual Image Generation Project
## Master Index & Instructions

**Project:** Visual comparison of Shopify vs WooCommerce setup for digital product stores
**Style:** LEGO instruction manual aesthetic
**Purpose:** Executive communication - showing complexity differences at a glance

---

## Files in This Project

| File | Description | Images |
|------|-------------|--------|
| `shopify_lego_manual_prompts.md` | Complete Shopify manual (10 pages) | 10 |
| `woocommerce_lego_manual_prompts.md` | Complete WooCommerce manual (14 pages) | 14 |
| `comparison_hero_prompts.md` | Side-by-side comparison shots | 3 |
| **Total** | | **27 images** |

---

## The Story We're Telling

### Shopify (10 pages)
**Narrative:** "Fast and easy, but you'll need an expansion pack"
- Quick account setup
- Guided theme selection
- Simple product creation
- **⚠️ STOP: Digital Downloads app required (Page 6)**
- Payment choice with hidden fee trap
- Clean launch

**Key visual moment:** The separate "Digital Downloads Expansion" box that's required but not included.

### WooCommerce (14 pages)
**Narrative:** "More pieces, more steps, but everything's in the box"
- Hosting selection (extra step)
- WordPress + WooCommerce installation
- Overwhelming theme aisle
- Built-in digital downloads (no expansion!)
- Technical webhook configuration
- Complex tax setup
- Comprehensive testing
- Complete build

**Key visual moment:** No expansion packs needed - badge says "EVERYTHING INCLUDED"

---

## Generation Instructions

### Using Claude Code with Nano Banana MCP

1. **Verify MCP is configured:**
   ```
   Check that nano-banana MCP server is running
   Verify API key has billing enabled
   ```

2. **Generate images sequentially:**
   ```
   For each prompt in the .md files:
   - Copy the prompt (content between ``` markers)
   - Use: nano-banana:generate_image with the prompt
   - Save with the specified filename
   - Use continue_editing if refinements needed
   ```

3. **Recommended settings:**
   - Aspect ratio: 3:4 (portrait, like a real manual page)
   - Resolution: 2K (good quality, reasonable cost)
   - Enable "thinking" for complex prompts

### Using Google AI Studio Directly

1. Go to [aistudio.google.com/banana-pro](https://aistudio.google.com/banana-pro)
2. Select Nano Banana Pro (Gemini 3 Pro Image)
3. Copy each prompt from the .md files
4. Generate and download each image
5. Use chat mode for iterative refinement

### Generation Order

**Recommended sequence:**
1. Shopify Page 1-10 (establish the style)
2. WooCommerce Page 1-14 (maintain consistency)
3. Comparison/hero images (reference both manuals)

**Why this order:**
- Shopify is simpler, good for establishing visual style
- WooCommerce can then match the established aesthetic
- Comparison images need both manuals for reference

---

## Style Consistency Checklist

Ensure all images maintain:

- [ ] Clean white background
- [ ] LEGO minifigure style (simple, friendly)
- [ ] Numbered step circles (1, 2, 3...)
- [ ] Consistent color coding:
  - Green = Shopify
  - Purple = WooCommerce
  - Blue = WordPress
  - Grey = Infrastructure/hosting
  - Orange = Extensions/plugins
- [ ] Isometric/3/4 view for builds
- [ ] Dotted lines for connections
- [ ] Arrows for flow/direction
- [ ] 3:4 aspect ratio (portrait)

---

## Key Scenes to Nail

These are the most important images - spend extra time on refinement:

### Shopify
1. **Page 1 (Parts)** - The two-box situation must be immediately clear
2. **Page 6 (STOP)** - The "expansion required" interruption
3. **Page 8 (Payments)** - The fork showing the 2% fee trap

### WooCommerce
1. **Page 1 (Parts)** - More pieces but "ALL INCLUDED" badge
2. **Page 5 (Themes)** - The overwhelming warehouse aisle
3. **Page 8 (Webhooks)** - The technical complexity peak
4. **Page 9 (Taxes)** - The EU VAT horror/relief moment

### Comparison
1. **Hero shot** - Two manuals on table with clear thickness difference and Shopify's expansion box

---

## Output Structure

```
manual_images/
├── shopify/
│   ├── shopify_manual_01_parts.png
│   ├── shopify_manual_02_account.png
│   ├── shopify_manual_03_dashboard.png
│   ├── shopify_manual_04_theme.png
│   ├── shopify_manual_05_products.png
│   ├── shopify_manual_06_stop_expansion.png
│   ├── shopify_manual_07_digital_downloads.png
│   ├── shopify_manual_08_payments.png
│   ├── shopify_manual_09_tax_email_legal.png
│   └── shopify_manual_10_launch.png
├── woocommerce/
│   ├── woo_manual_01_parts.png
│   ├── woo_manual_02_hosting.png
│   ├── woo_manual_03_wordpress.png
│   ├── woo_manual_04_woocommerce.png
│   ├── woo_manual_05_theme.png
│   ├── woo_manual_06_products.png
│   ├── woo_manual_07_stripe.png
│   ├── woo_manual_08_webhooks.png
│   ├── woo_manual_09_taxes.png
│   ├── woo_manual_10_testmode.png
│   ├── woo_manual_11_email_legal.png
│   ├── woo_manual_12_testing.png
│   ├── woo_manual_13_golive.png
│   ├── woo_manual_14_complete.png
│   └── woo_manual_15_troubleshooting.png (optional)
└── comparison/
    ├── comparison_hero_manuals.png
    ├── comparison_sidebyside_builds.png
    └── comparison_stats_card.png
```

---

## Cost Estimate

At Nano Banana Pro pricing (~$0.134 per 2K image):

| Set | Images | Est. Cost |
|-----|--------|-----------|
| Shopify manual | 10 | ~$1.34 |
| WooCommerce manual | 14 | ~$1.88 |
| Comparison images | 3 | ~$0.40 |
| Refinements (~50%) | ~14 | ~$1.88 |
| **Total** | ~41 | **~$5.50** |

---

## After Generation

Once all images are generated:

1. **Review for consistency** - Do they feel like a cohesive set?
2. **Check key story moments** - Are the expansion pack and complexity visible?
3. **Assemble into presentation** - Can use in slides, documents, or as actual printed manuals
4. **Create GIF/animation** (optional) - Flip through pages like a real manual

---

## Questions?

The prompts are comprehensive but can be refined. Key adjustments you might want:

- **More humor?** Add more minifigure expressions, visual gags
- **More technical?** Add more detail to the complex steps
- **Simpler?** Reduce detail, more iconic/symbolic
- **Different style?** Could adapt to IKEA, airplane safety card, etc.

Good luck with the generation! 🧱
