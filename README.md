# One-Take Filmmaking

An agent skill for staging a scene in one continuous shot. Plan where the actors move, when the camera follows, and what the audience discovers at each turn.

```bash
npx skills add marketingskills/one-take-filmmaking
```

## Try a scene

> Use $one-take-filmmaking to block a 30-second ad in one unbroken shot. An apprentice is about to throw away the first bowl she made. Her teacher quietly buys it. One workshop, two actors, no dialogue. Give me the floor plan, a timed cue sheet and a playable blocking board. Find a way to show the purchase and her reaction without cutting.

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

The skill works on its own or alongside [AI Filmmaking](https://github.com/marketingskills/ai-filmmaking).
