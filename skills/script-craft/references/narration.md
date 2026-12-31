# Script authoring

From this skill's root, use Python 3.10+.

    python scripts/build.py talk.json script.html
    python scripts/build.py talk.json script.html --rate 270

    {"title":"발표 연습","target":60,"slides":[
      {"id":"cover","title":"위치 갱신","seconds":7,
       "speech":["오늘은 위치 갱신 방법에 대해서 발표하겠습니다."]},
      {"id":"example","title":"위치 갱신 간격","seconds":40,"pause":4,
       "speech":["초록 점은 실제 위치입니다.","파란 원은 지도에 표시한 마지막 위치입니다."],
       "cue":"두 점이 벌어질 때 잠시 정지","emphasis":["마지막 위치"]}
    ]}

Use UTF-8 JSON. Use one item per spoken paragraph. target, seconds (allocation including demonstration), pause (additional silence in the estimate) are in seconds. Preserve slide IDs and titles from a companion plan, if present. Shared plans may have visual fields or source references. These are not rendered by the script builder. An HTML script only needs the script fields, not an installed deck skill.

## Voice

- “작업자가 코너를 돌아도 지도에는 잠시 코너 앞 위치가 남습니다.” Start with an observable event. Follow with its cause, then the design choice.
- “왼쪽은 같은 기록에서 표본을 줄인 결과입니다. 오른쪽에서는 움직임이 복잡한 경로를 비교했습니다.” Only say this if the layout supports it.
- “이 값은 경로의 모양을 비교한 결과입니다. 방향 전환을 얼마나 빨리 감지했는지는 따로 확인해야 합니다.” Then point to the matching example.
- Research updates: start from the last decision and explain what changed, measured results, limits and next test. Technical lessons: example, mechanism, comparison, application. Adapt to the requested language.
- For Korean speech read numbers and units naturally. Keep figures verbatim if provided. Keep cues out of speech. Put a separate bridge sentence only when needed.

## Rehearsal

Default 280 non-space characters per minute is a rough Korean starting estimate, not a measured rate. Set rate or --rate for other languages and speeds. Check numbers, acronyms and formulas by reading them aloud. When using an observed rate that already includes demonstrations, avoid counting the same pauses twice. Do not force a cut without resolving competing constraints.

Arrow keys, selector and paragraph clicks switch the active timed section. Scrolling alone does not switch it. Start pauses/resumes. Save ends the current run and stores up to 20 records locally. Reset clears the active run, not saved records. Export a JSON copy if needed. Browser storage on file URLs may be unavailable. Only compare complete runs for a calibrated rate. Keep rehearsal records private.
