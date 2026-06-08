# Design Direction

The UI should be as simple as possible and should put the PDF at the front of the experience. Material Design is a reference for clarity, spacing, hierarchy, and interaction behavior, but the app should not become visually decorative or component-heavy.

The primary design goal is a PDF-first reading workstation: the document should occupy the user's attention, and every surrounding control should feel secondary.

## Principles

- make the PDF or future HTML reading surface the dominant visual area
- keep sidebars narrow, quiet, and clearly secondary to the paper
- show PDF thumbnails in the paper switcher so users can recognize papers visually without opening new tabs
- use Material Design-inspired hierarchy only where it improves clarity: app bar, tabs, primary actions, and compact controls
- avoid decorative cards, large headers, illustrations, gradients, and visual effects that compete with the PDF
- prefer flat, low-noise panels with subtle borders over heavy elevation
- keep typography readable for long research sessions, with strong contrast and restrained text density
- use rounded corners conservatively, around 8px for panels and controls unless Gradio defaults require adjustment
- reserve the primary action color for AI assistance actions, not general decoration
- preserve responsive behavior across laptop and tablet-sized screens
- hide or collapse nonessential controls when the reading surface needs more room
- show selected text actions as compact, contextual controls that do not cover the document
- keep term history compact and secondary so it does not become a notes dashboard
- show model status as a small badge, not a large alert, unless the model is unavailable

The visual target is a minimal, Material-informed reading dashboard: calm, functional, scannable, and centered on the paper.

## PDF-First Layout Target

- center panel: largest area, dedicated to the active PDF or future HTML reading mode
- left sidebar: compact paper management with thumbnail-based PDF switching tabs/list and upload controls
- right sidebar: collapsible or narrow AI companion with tabbed tools, selected text actions, and term history
- top app bar: minimal product identity and compact local-model status only

The center reading surface should visually dominate both desktop and tablet layouts. Side panels should support the reading workflow without making the app feel like a dense admin dashboard. Thumbnail tabs should stay small and should never compete with the active PDF for attention.

## Interaction Style

- paper switching should feel immediate and should not open new browser tabs
- AI actions should be explicit button-triggered actions, not automatic interruptions
- translation assistance should be opt-in and target-language aware
- summary, section summary, and dictionary outputs should be compact enough to scan while reading
- controls should not cover or visually interrupt the PDF
- when screen space is limited, prioritize the document viewer over companion panels
