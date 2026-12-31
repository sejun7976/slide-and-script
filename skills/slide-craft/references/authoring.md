# Slide authoring

Use Python 3.10+ with paths relative to this skill's root. Keep each talk in a new working directory. No runtime network or npm dependency.

    python scripts/build.py talk.json deck.html
    python scripts/build.py talk.json previews --preview

The preview command produces lab.html, paper.html and night.html from the same opening, explanation and data slides. Open each file and show the actual user previews if requested. Make a copy of the JSON and store chosen theme there. Use custom CSS or an original visual design for references outside these presets. Never change installed defaults on your own.

## Plan

    {"title":"실험 결과","theme":"lab","slides":[
      {"id":"cover","title":"위치 오차","subtitle":"실험 개요"},
      {"id":"test","group":"실험","title":"두 조건의 차이","panels":[
        {"heading":"A","metric":"2 m"},{"heading":"B","metric":"1 m"}],
        "takeaway":"설명용 수치"}
    ]}

UTF-8 JSON. Optional top-level label, lang (ko), font (licensed WOFF2 path under the plan folder), css (trusted stylesheet). Lab uses a white 1440×810 stage, Pretendard if available, bold black headers, blue data, green secondary information, section tabs, page number and yellow underline. Paper uses warm colors with serif titles. Night emphasizes demos. Save an approved variant by keeping its CSS, local font and theme alongside the source. Do not distribute third-party assets without permission.

A slide needs a stable lowercase id, title and panels or scene. The cover uses title and subtitle. Subsequent group names generate tabs. Names, units and main facts should stay consistent with speech, but the renderer ignores speech, emphasis, seconds, cue and source. Use line breaks in headings intentionally.

## Layout recipes

- Cover: short two-line title, optional speaker, paper title and metadata. Avoid a long agenda.
- Contrast / three methods: two or three equal panels with the same categories and units. Use heading and items (array of strings). For time comparisons use two tracks sharing one clock.
- Workflow / equation: scene with sequential data-step elements. Keep a whole expression visible when highlighting a term.
- Device / figure / experiment: media plus alt in one panel, short conditions in the other. Local PNG/JPEG/GIF/WebP/MP4/WebM only. Use a poster in custom scenes when print matters. No remote sources.
- Evidence: a table of rows including headers, a metric with units, or bars as pairs of label and percentage (0–100). For signed or absolute quantities draw an SVG with explicit scales.
- Limit and proposed test: separate observation and hypothesis. State the comparison baseline.
- Milestones / schedule: use a table with stage, status and next test. Close with a single concrete result or decision.

## Custom scenes

Trusted local HTML in scene replaces panels. It is included verbatim and can execute code. Never embed raw untrusted content or speaker notes. Use inline SVG, CSS and narrowly scoped JS. Prefix IDs by slide ID. Use data-step on sequential elements. Navigation, pause, replay and thumbnails are built in. CSS animation follows pause. If using JS animation, listen on the section for deck:reset, deck:play, deck:pause and deck:step (detail.step). Reset elapsed time and cancel stale animation frames. A script inside a scene can locate its section with document.currentScript.closest('section'). Do not depend on slide numbers. Avoid camera movement or rapid flashes. Ensure meaningful static frames when motion is reduced.

Keys: arrows or space to navigate, Home/End, G overview, L laser pointer, P pause, R replay, F fullscreen. Swipe on touch. Print through the browser if requested. Verify custom material in print and on re-entry. When editing a deck without plan JSON preserve the existing implementation unless the user approves migration.
