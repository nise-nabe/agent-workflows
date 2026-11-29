---
name: intellij-ui-guidelines
description: >-
  Design or audit IntelliJ Platform plugin UI against the official JetBrains UI
  Guidelines. Use when creating or reviewing tool windows, dialogs, Swing panels,
  master-detail layouts, group headers, toolbars, empty states, inline help text,
  or UI copy in an IntelliJ plugin.
---

# IntelliJ UI Guidelines workflow

Use the official JetBrains UI Guidelines as the source of truth:
<https://plugins.jetbrains.com/docs/intellij/ui-guidelines-welcome.html>

Read the smallest relevant set of pages before changing UI:

| Task | Required reading |
|------|------------------|
| Arrange controls or audit spacing | `layout.html`, `groups-of-controls.html` |
| Add or audit section titles | `group-header.html` |
| Build or audit tool windows | `tool-window.html` when available, plus `toolbar.html` and `empty-state.html` |
| Build or audit master-detail UI | `groups-of-controls.html`, `empty-state.html`, `toolbar.html` |
| Add explanatory text | `inline-help-text.html`, `context-help.html` when available |
| Change labels, actions, or status copy | `writing-short.html`, `capitalization.html`, `punctuation.html` |
| Choose implementation primitives | `ui-faq.html` and the relevant component page |

The guideline pages move occasionally. If a URL is missing, use the Plugin SDK UI
Guidelines index or the archived `JetBrains/ui` repository to find the current
canonical page; do not rely on memory alone. Treat archived code snippets as
guidance, not proof of API spelling: verify methods against the target IntelliJ
Platform because names can drift (for example `ValidationInfo.withOKEnabled()`).

## Design order

1. Identify the UI type first: dialog, vertical or horizontal tool window,
   master-detail layout, list/tree/table, or form.
2. Choose grouping before choosing decorations:
   - Use group headers only when each group has no more than 10 controls and all
     groups fit within about two default dialog heights.
   - Do not add group headers when every group has three or fewer controls;
     separate those groups with vertical insets instead. In mixed layouts, avoid
     adding a header to a small group when its field labels already explain it.
   - Use tabs when a group has more than 10 controls or the groups occupy more
     than two default dialog heights, and there are no more than 8 groups.
   - Use master-detail when there are more than 8 groups or the number of groups
     can change.
3. Use insets to show relationships. Avoid spacing that accidentally makes
   unrelated controls look grouped.
4. Only then consider separators. Prefer the standard splitter or a subtle theme
   border over custom heavy containers.

## Tool windows and master-detail layouts

- Vertical tool windows are usually appropriate for trees; horizontal tool
  windows are usually appropriate for tables, wide content, and master-detail
  panels.
- Use a horizontal toolbar for vertical tool windows and a vertical toolbar for
  horizontal tool windows. Toolbars for lists, trees, and tables belong at the
  top of the control.
- Keep master and detail visually connected. If orientation changes responsively,
  update detail borders with the orientation: a top divider for stacked layouts
  and a side divider for side-by-side layouts.
- Do not place independent controls to the right of a list, tree, or table in a
  way that makes them look like detail controls.
- Empty master areas need explanatory empty state text and actions. Empty detail
  areas normally do not need explanations.

## Swing implementation checklist

- Create all borders and insets with `JBUI.Borders` / `JBUI.Insets`; do not use
  DPI-agnostic Swing border factories or raw pixel insets.
- Use theme-aware colors (`JBColor`, `JBUI.CurrentTheme`, or `UIUtil` helpers).
  Do not hard-code `Color` values.
- Use `UIUtil.getContextHelpForeground()` or the platform panel/comment helpers
  for inline help text instead of disabled-label colors as a workaround.
- Keep labels left-aligned. Do not indent form contents merely to decorate a
  group unless the guidelines or surrounding IDE UI establish that relationship.
- Use `TitledSeparator` or the platform-recommended titled border for valid
  group headers. Keep headers short, in title capitalization, preferably no
  more than four words, and avoid generic labels such as “General” or “Options”.
- For rarely used or advanced groups, prefer collapsible group headers collapsed
  by default.
- Size list/tree/table controls so common values are visible. In constrained
  detail panes, wrap long values and provide tooltips instead of requiring
  horizontal scrolling.
- Cell renderers are reused: reset tooltip, font, border, foreground, and other
  optional state for every cell, and convert view indices to model indices in
  sortable tables.
- Put user-visible strings in the plugin resource bundle. Escape dynamic values
  before embedding them in HTML.

## UI copy checks

- Use the ellipsis character `…` (U+2026), never three dot characters.
- Use an ellipsis for ongoing process text such as “Searching…” and for actions
  that require further input; immediate actions do not use one.
- Do not end a single-sentence label or short status text with a period.
- Keep group headers and labels short and scannable. Follow the guideline pages
  for capitalization instead of applying sentence/title case inconsistently.

## Audit procedure

When asked to audit an existing IntelliJ plugin UI:

1. Inventory user-facing containers first: tool window factories, panels,
   dialogs, renderers, and resource-bundle keys used by them.
2. Compare each container with the design-order rules above before changing
   implementation details.
3. Report or fix only concrete violations. Do not restyle working IDE-like UI
   merely because a different look is possible.
4. Prefer minimal platform-native changes: spacing, standard borders, standard
   splitters, correct grouping, and copy fixes.
5. Verify with compilation and the repository's UI/test workflow. For visual
   changes, inspect the running IDE or attach a screenshot when practical.
6. In the final summary, name the guideline rule that motivated non-obvious UI
   changes.
