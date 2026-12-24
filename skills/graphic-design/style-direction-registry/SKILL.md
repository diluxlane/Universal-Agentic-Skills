---
name: style-direction-registry
description: Choose and hold a named visual direction instead of describing one: a registry of roughly fifty style names with the token shape each one implies (colour roles, type scale and weights, radii, spacing) and the rules that make it recognisable. Use when a project needs a visual direction picked deliberately, when two directions must be compared, when a brief says premium, playful or editorial and someone has to turn that into decisions, or when a new surface must match an existing direction.
metadata:
  version: "1.0.0"
  maturity: "L1"
  category: "graphic-design"
  permission_class: "R0-R2"
---

# Style direction registry

Most visual arguments are actually vocabulary problems. "Make it feel premium" and "make it feel like a game" are not decisions; "editorial", "bento", "brutalist", "riso" and "glassmorphism" are, because each one implies a set of values someone can accept or reject.

This skill supplies the names and the shape of the decision. It does not supply finished token sets; those come from the brand or from the foundations work.

## The direction families

- **Quiet and structural**: minimal, modern, clean, mono, refined, spacious, square, professional, corporate, enterprise.
- **Editorial and narrative**: editorial, storytelling, contemporary, premium, expressive, immersive.
- **Loud and graphic**: bold, dramatic, vibrant, colorful, brutalism, neobrutalism, retro, vintage, terracotta.
- **Material and dimensional**: glassmorphism, claymorphism, neumorphism, material, skeuomorphic, gradient, geometric, perspective.
- **Playful and illustrative**: friendly, playful, sketch, doodle, paper, cafe, bento, dithered, riso.
- **System and product**: shadcn, ant, fluent, fluent-like, basic, sleek, levels.
- **Atmospheric and themed**: cosmic, fantasy, futuristic, matrix, neon, pacman, tetris, sega, roku, stitch.

The names are descriptive, not official. Several describe a recognisable product or era; that is why they are useful in a conversation and why they are not a licence to imitate a living brand.

## Choosing

1. **Name the intent**: product type, audience, the feeling wanted, and the one thing the interface must never feel like.
2. **Shortlist two or three directions from different families**, not three shades of the same one. Comparing minimal against editorial is a decision; comparing minimal against clean is a preference.
3. **For each, write the token shape it implies**: colour roles (surface, text, accent, and how many of each), the type scale and weight range, the radius language, the spacing density, and the shadow or border habit. If two directions produce the same token shape, they are the same direction.
4. **Check the constraints before committing**: contrast pairs on the intended backgrounds, the smallest text size the direction can survive, and how it behaves at 320px wide.
5. **Pick one and write down what it excludes.** A direction that excludes nothing will drift within a week.

## Holding it

A direction survives on rules, not adjectives. Write the rules that make it recognisable: which radii are allowed, whether shadows exist, how many type weights may appear, whether borders or space carry grouping. Then treat any exception as a change to the direction rather than a one-off.

## Token shape per direction (the decision, not the values)

| Direction family | Colour | Type | Radius | Space | Depth |
| --- | --- | --- | --- | --- | --- |
| Quiet and structural | One accent, generous neutrals | One family, two or three weights | Small and consistent | Generous, few steps | Flat, borders over shadows |
| Editorial | Two or three colours, one dominant | A display face plus a text face | None or minimal | Wide margins, tight leading | Flat, rules and whitespace |
| Loud and graphic | Saturated, high contrast | Heavy weights, tight tracking | Mixed or deliberately crude | Dense | Hard shadows, offset blocks |
| Material and dimensional | Tinted surfaces | One family, medium weights | Large and soft | Airy | Layered, blur and shadow |
| Playful and illustrative | Warm, several colours | Rounded or characterful | Large | Bouncy, uneven | Soft, hand-drawn |
| System and product | Semantic tokens only | One family, strict scale | Small, uniform | Strict scale | Subtle, elevation levels |

## Limits

The registry gives names and the shape of a decision. It does not give you values that are correct for a specific brand, and it does not replace contrast, measure and grid checks. A direction chosen from a name alone is a mood board; a direction with token shape, exclusions and rules is a system.
