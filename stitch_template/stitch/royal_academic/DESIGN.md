# Design System Document

## 1. Overview & Creative North Star: "The Academic Curator"
The objective of this design system is to transcend the standard "digital resume" and create a high-end, editorial experience for Thai pedagogical excellence. We are moving away from the rigid, grid-heavy "template" look. 

**Creative North Star: The Academic Curator.** 
The UI should feel like a bespoke gallery exhibition—authoritative yet airy. We achieve this through **intentional asymmetry**, where large editorial typography overlaps subtle tonal containers, and high-contrast "Royal Gold" accents serve as anchors for the eye. By utilizing wide tracking, generous white space, and layered depth, we present the teacher’s Performance Agreement (PA) not as a checklist, but as a prestigious professional narrative.

---

## 2. Colors: Royal Tonalism
This palette is rooted in the prestige of Thai tradition but executed with modern restraint. We avoid "yellow" in favor of metallic depth and sophisticated neutrals.

### Palette Strategy
*   **Primary (#735C00 / #D4AF37):** Used for "Signature Moments"—hero headers, call-to-action buttons, and key achievement highlights.
*   **Surface Hierarchy:** We utilize the `surface` tokens to create a "Paper on Stone" effect. 
    *   `surface_container_lowest (#ffffff)` is our primary canvas.
    *   `surface_container_low (#e9f5ff)` provides a cool, professional contrast for secondary sections.
*   **The "No-Line" Rule:** Prohibit the use of `1px solid` borders for sectioning. Boundaries must be defined solely through background color shifts. A `surface_container_high` card sitting on a `surface` background is the only way to define a container.
*   **The "Glass & Gradient" Rule:** Use Glassmorphism for floating navigation bars or overlay modals. Use `surface_container_lowest` at 80% opacity with a `20px` backdrop-blur. 
*   **Signature Textures:** Apply a subtle linear gradient from `primary` (#735C00) to `primary_container` (#D4AF37) at a 135-degree angle for primary buttons to simulate a brushed-gold finish.

---

## 3. Typography: The Editorial Voice
We pair the intellectual authority of a Serif (for Thai/Latin headings) with the modern clarity of a Sans-Serif (for body content).

*   **Display & Headlines (Noto Serif):** Used for names, section titles, and major PA metrics. The serif conveys academic tradition and prestige.
    *   *Strategy:* Use `display-lg` for the educator's name with `-0.02em` letter spacing to feel "locked" and professional.
*   **Title & Body (Be Vietnam Pro / Sarabun):** These sans-serifs provide the "Modern & Accessible" balance. 
    *   *Strategy:* Use `body-lg` for descriptive text. Ensure a line height of `1.6` to maintain readability during long evaluations.
*   **Labels:** Use `label-md` in all-caps with `0.1rem` letter spacing for categories (e.g., "PROFESSIONAL DEVELOPMENT") to create an organizational "tag" feel.

---

## 4. Elevation & Depth: Tonal Layering
Traditional shadows are too heavy for an academic portfolio. We use **Ambient Light** and **Tonal Stacking**.

*   **The Layering Principle:** Depth is achieved by stacking. Place a `surface_container_lowest` card on a `surface_container_low` background. The slight shift in brightness provides all the separation needed.
*   **Ambient Shadows:** If a "floating" effect is required (e.g., a featured certificate), use an extra-diffused shadow: `box-shadow: 0 20px 40px rgba(14, 29, 38, 0.05)`. Note the use of `on_surface` (#0E1D26) as the shadow tint—never use pure black.
*   **The "Ghost Border" Fallback:** If a border is required for accessibility on form fields, use the `outline_variant` token at **20% opacity**. 100% opaque borders are strictly forbidden.

---

## 5. Components

### Cards & Lists
*   **Evidence Cards:** Used for certificates. Use `surface_container_lowest` with a `xl` (0.75rem) rounded corner. **Forbid dividers.** Separate information using the Spacing Scale `4` (1.4rem) between elements.
*   **Activity Lists:** Use vertical white space (Spacing `3`) and a `primary` color vertical accent bar (2px width) on the left side of the active item instead of a box.

### Buttons
*   **Primary:** Gradient of `primary` to `primary_container`. Text in `on_primary`. Shape: `md` (0.375rem).
*   **Secondary:** Ghost style. No background. `outline` text. On hover, transition to `surface_container_high`.

### Input Fields
*   **Modern Form:** No bottom line or full box. Use a subtle `surface_container_low` background fill with `sm` rounded corners. The label should be in `primary` to guide the eye.

### Signature Component: The "PA Progress Ring"
*   For evaluation metrics, use a thick-stroke SVG circle using `primary` for the progress and `outline_variant` (at 15% opacity) for the track. Place `title-lg` text in the center.

---

## 6. Do's and Don'ts

### Do
*   **DO** use intentional asymmetry. Offset images to the right of text blocks to create a dynamic, editorial feel.
*   **DO** use the `primary_fixed_dim` (#E9C349) for subtle hover states on gold elements.
*   **DO** leave "breathing room." Use Spacing `16` (5.5rem) or `20` (7rem) between major sections to emphasize importance.

### Don't
*   **DON'T** use 1px black borders. It breaks the "Royal" elegance and feels like a default spreadsheet.
*   **DON'T** use harsh shadows. If the user can notice the shadow, it’s too dark.
*   **DON'T** crowd the navigation. Limit the top-tier nav to 5 essential items to maintain the "Academic Curator" focus.
*   **DON'T** use standard "Warning Red" for errors if possible; use `error` (#BA1A1A) with a high-contrast `error_container` background to maintain the sophisticated palette.