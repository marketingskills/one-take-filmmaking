# One-Take Filmmaking

Stage a story in one continuous shot. Plan where people move, when the camera follows and what the audience discovers. Play the route against a timed cue sheet.

[Marketing Skills](https://marketingskills.net/skills/one-take-filmmaking/) · [Install](#install) · [Try it](#try-it) · [Related skills](#related-skills) · [Licence](LICENSE)

## Install

```bash
npx skills add marketingskills/one-take-filmmaking
```

## Try it

> Use $one-take-filmmaking to block a 30-second ad in one unbroken shot. An apprentice is about to throw away the first bowl she made. Her teacher quietly buys it. One workshop, two actors, no dialogue. Give me a floor plan, timed cues and a playable blocking board.

[Download two playable examples](https://github.com/marketingskills/one-take-filmmaking/releases/tag/v1.0.0). Open either HTML file in a browser. *The Bow* follows two dancers for 24 seconds. *The Last Loaf* uses a fixed camera for a 15-second bakery spot.

For an existing take, give the agent your clip or timecoded notes and ask where attention first slips. For a strict single take, the skill keeps the camera continuous. It also covers hidden joins when an apparent one-take effect is the brief.

## Play The Bow

A dancer walks into applause. She starts to bow, catches herself and looks into the wing. Who is the applause for?

![The Bow at ten seconds, showing the floor plan, projected two-shot and cue for the handclasp](preview.png)

From this repository with Python 3.8 or later, run the following command and open the resulting HTML file in a browser.

```bash
python3 scripts/board.py assets/bow.json rehearsal.html
```

Scrub from 7 to 10 seconds. Watch the second dancer enter the frame. Then jump to 21 seconds and see who occupies the original pool of light. The silhouettes show position and scale. The cue sheet supplies the performance. The board works offline with no Python packages to install.

## Inside the skill

- [Six scene studies](references/studies.md) draw on film analysis and interviews with directors, cinematographers, operators and visual effects artists.
- [Blocking and rehearsal](references/blocking.md) covers staging in depth, changes of attention, dialogue, suspense and timing repairs.
- [Board guide](references/board.md) explains the [editable scene](assets/bow.json) and how to build a new one.
- [Production notes](references/production.md) cover live capture, Blender previz, AI direction and matching separate plates.

## Related skills

- [Commercial Visual References](https://github.com/marketingskills/commercial-visual-references) · Find visual references for a specific directing decision.
- [AI Filmmaking](https://github.com/marketingskills/ai-filmmaking) · Test a film in Blender before committing to the final shots.
- [Creative Multiverse](https://github.com/marketingskills/creative-multiverse) · Explore several ways to tell the same story.

## License

[MIT](LICENSE)
