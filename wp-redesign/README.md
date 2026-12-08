# ThankGod Properties redesign (thankgodproperties.com)

- `tg.css` - global design system (navy #000040 + gold #CC9933, Fraunces/Manrope, Liquid Glass on nav/controls only). Installed in WordPress → Appearance → Customize → Additional CSS.
- `build.py` - generates every page section, the header and the footer. `python3 build.py` writes:
  - `elementor/*.json` - Elementor data imported into the draft pages and Xpro header/footer templates
  - `preview/*.html` - local previews
- Images live in `../wp-assets/` and in the WordPress Media Library (2026/12).
