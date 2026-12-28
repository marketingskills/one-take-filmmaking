# Test a route with the blocking board

From the skill folder, run with Python 3.8+ and a fresh output filename.

```bash
python3 scripts/board.py assets/bow.json rehearsal.html
```

Open the result in a browser. It works offline. Play at speed, drag the time control, or jump to a cue. The overhead shows full routes, marks and the current camera angle. The right view projects upright figures through a level 16:9 camera. The list below is the complete cue sheet. A cue describes what should happen during its interval. Its intended reading is a hypothesis.

## The Bow · 24 seconds

Two dancers face the house on the south side. A veteran walks into applause, starts to bow and stops. Someone is waiting in the wing. She leads the newcomer out as if to share a bow, then steps away and joins the applause. The first and last views both offer a solo bow. The person entitled to take it has changed.

- **0–7 s.** Track parallel, then approach. Keep the lead sharp. At the stop let the unfinished bow and eyeline play before leaving her. Keep enough side light to read the waiting figure once the frame reaches the wing.
- **7–13 s.** Look ahead of the lead's reach. In the example at 24 fps the second proxy starts entering near 8.79 s and its centre enters near 9.08 s. The two performers share a depth plane. Settle before the clasp at 12 s. Check that the wing stays hidden until the gaze motivates the pan.
- **13–18 s.** The nod releases the return. Hold a two-shot and adjust focus for the retreat. If the entrance runs late, shorten the hesitation before the nod within the performers' comfort. Keep the final bow intact.
- **18–24 s.** Let the lead retreat into depth. Keep focus with the newcomer. The lead's clapping hand and upright posture must remain readable. Preserve the rise from the bow.

**Compare two versions.** Move the newcomer from x = 7.6 to x = 6.1 for the opening through 7 s and set x = 7.6 again at 10 s. This brings them into view by the first stop. They slip out of frame during the push in and move toward the wing during the pursuit. The audience now sees someone trying to leave. Does the lead look generous or desperate? For a clean comparison of framing alone, keep all actors fixed to their original paths and widen the field of view to 92°.

**Simpler route.** Keep the camera at [4, 0.6, 0] from 4 through 7 s, then turn from there to cover the invitation. Check the smaller scale of the handclasp. Preserve the same return to the light and hold through the release.

## Adapt the plan

Copy [bow.json](../assets/bow.json) into the project. Set these fields and regenerate to a new file.

| Field | Meaning |
|---|---|
| title, room | Scene name and [width, depth] in metres. Origin at lower left. X goes right, Y goes up the plan. Include any offscreen working space. |
| fov, height | Horizontal field of view in degrees and lens height in metres. Both remain constant. |
| marks | Named [x, y] points such as a door, desk or light. Use an empty object for none. These labels do not obstruct the lens. |
| actors | Unique names in the order used at every key. Use short labels. |
| keys | Each row is [seconds, [camera X, camera Y, yaw], [actor X, actor Y], …]. Start at zero. End on the duration. Supply every position at every key. Repeat positions to hold. |
| beats | Each row is [start second, title, direction, intended reading]. Start at zero, increasing up to but excluding the duration. A beat lasts until the next cue or the end. |

Yaw is clockwise from positive Y. Use 90 for right, 180 for down. Angles interpolate numerically. To move two degrees from 359, use 361. Add intermediate keys at corners or for changes in pace. For a locked shot, repeat the camera triple throughout.

The generator validates structure, increasing times and room bounds. It will refuse to overwrite a file. It cannot judge acting, timing or physical clearance. The view uses straight segments, flat 1.75 m proxies and depth ordering. It omits set geometry, lighting, focus, facing, gestures and operator footprint. The exact visual reveal, contact, bowed posture and collision checks still need a rehearsal or a 3D pass. Keep the JSON with the HTML to revise the plan.
