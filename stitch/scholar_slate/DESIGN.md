# Design System: The Academic Curator

## 1. Overview & Creative North Star: "The Distinguished Archive"
The standard educational portfolio often feels like a digital filing cabinet—stiff, boxed-in, and utilitarian. This design system rejects the "template" look in favor of **The Distinguished Archive**. 

Our Creative North Star is a high-end editorial experience that treats a teacher's Performance Agreement (PA) not as a chore, but as a curated exhibition of professional mastery. We achieve this through:
*   **Intentional Asymmetry:** Breaking the rigid grid with "off-center" headings and overlapping media elements to create a sense of bespoke craftsmanship.
*   **Tonal Depth:** Replacing harsh 1px borders with sophisticated background shifts and layered surfaces.
*   **Authority through Scale:** Using a dramatic contrast between massive `display-lg` headlines and high-readability `body-md` text to establish a clear, professional hierarchy.

---

## 2. Colors & Surface Philosophy
We move beyond "blue and gold" by utilizing a tiered monochromatic blue foundation punctuated by "Academic Gold" accents.

### The "No-Line" Rule
**Explicit Instruction:** Do not use 1px solid borders to define sections. All spatial boundaries must be created through background color shifts. 
*   Place a `surface_container_lowest` card on a `surface_container_low` background. 
*   The transition from a `background` (#f8f9fe) section to a `surface_container` (#edeef3) section is the only divider you need.

### Surface Hierarchy & Nesting
Treat the UI as a series of stacked, fine-paper sheets. 
1.  **Level 0 (Base):** `background` — The canvas.
2.  **Level 1 (Sections):** `surface_container_low` — Large structural areas.
3.  **Level 2 (Cards):** `surface_container_lowest` — Individual content pieces.
4.  **Level 3 (Pop-overs):** `surface_bright` — High-importance floating elements.

### The "Glass & Gold" Signature
*   **Glassmorphism:** For floating navigation or "Quick Action" bars, use `surface_container_lowest` at 80% opacity with a `backdrop-blur(12px)`. This keeps the portfolio feeling airy and modern.
*   **Gradients:** Use a subtle linear gradient from `primary` (#004677) to `primary_container` (#1a5e97) for Hero sections. This adds "soul" and prevents the deep blues from feeling flat.

---

## 3. Typography: The Editorial Voice
We utilize a pairing of **Plus Jakarta Sans** for expressive impact and **Public Sans** for functional clarity. Both integrate seamlessly with Thai fonts like *Prompt* or *Sarabun*.

*   **The Power Scale:** Use `display-lg` (3.5rem) for section numbers (e.g., "01") or primary headings. Set these in `primary` with a `-0.02em` letter spacing to feel "tight" and authoritative.
*   **The Narrative:** `title-lg` and `title-md` should be used for evidence descriptions. 
*   **The Detail:** `label-sm` in `secondary` (#745b00) should be used for metadata like "Date Submitted" or "Standard Metric," acting as a gold seal of quality.

---

## 4. Elevation & Depth: Tonal Layering
Traditional shadows are often "dirty." We use light and tone to imply height.

*   **The Layering Principle:** Instead of a shadow, place a `surface_container_lowest` (#ffffff) element inside a `surface_container_high` (#e7e8ed) wrapper. The contrast creates an organic lift.
*   **Ambient Shadows:** When a shadow is non-negotiable (e.g., a hovering card), use:
    `box-shadow: 0 12px 32px -4px rgba(25, 28, 32, 0.06);`
    The shadow must be a tinted version of `on_surface`, never pure black.
*   **The "Ghost Border" Fallback:** If accessibility requires a stroke, use `outline_variant` (#c1c7d1) at **15% opacity**. It should be felt, not seen.

---

## 5. Components: Style & Execution

### Buttons
*   **Primary:** High-contrast `primary` fill with `on_primary` text. Use `rounded-md` (0.375rem). Use a 4px `primary_fixed` glow on hover.
*   **Secondary:** `secondary_container` (#fcd353) with `on_secondary_container` (#725a00). Reserved for "Submit" or "Finalize" actions.
*   **Tertiary:** Ghost style. No background, only `primary` text.

### Portfolio Cards & Evidence Blocks
*   **Constraint:** Forbid all divider lines (`<hr>`). 
*   **Structure:** Use `spacing-8` (2rem) of vertical white space to separate content. 
*   **Signature Element:** Every card should have a 4px vertical accent bar on the left side using `secondary_fixed` (#ffe089) to denote "In Progress" or `primary` to denote "Verified."

### Evidence Chips
*   Use `surface_variant` (#e1e2e8) with `on_surface_variant` (#414750) text. 
*   Shape: `rounded-full` (9999px) to contrast against the architectural squareness of the cards.

### Performance Inputs
*   **Text Fields:** Use `surface_container_low` as the fill color. On focus, transition the background to `surface_container_lowest` and add a 2px bottom-border of `primary`. Do not use full-boxed outlines.

---

## 6. Do’s and Don’ts

### Do
*   **Do** use asymmetrical layouts. Place a photo on the far left and the caption in the center-right to create "white space that breathes."
*   **Do** use `secondary` (Gold) sparingly. It is a highlighter, not a primary color.
*   **Do** utilize `surface_dim` (#d9dadf) for footer areas to "ground" the page.

### Don't
*   **Don't** use 100% black text. Always use `on_surface` (#191c20) for a softer, premium feel.
*   **Don't** stack more than three levels of surface nesting. It breaks the "clean" minimalist aesthetic.
*   **Don't** use standard 1px dividers between list items. Use a background shift of 2% or `spacing-4` (1rem) of clear air.

---

## 7. Signature Layout: The "PA Showcase"
When presenting evidence for a Performance Agreement:
1.  **Background:** `surface` (#f8f9fe).
2.  **Left Column (33%):** `display-sm` heading with a `secondary` accent dot.
3.  **Right Column (66%):** A `surface_container_lowest` card containing the evidence, floating over a slightly larger `primary_fixed` decorative "shadow box" offset by 12px.

This creates a layered, "curated" look that signals to evaluators that the content is of the highest professional caliber.