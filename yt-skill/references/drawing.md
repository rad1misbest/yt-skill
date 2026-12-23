# Drawing

Everything is code: flat colour, thick ink line, diagonal hatching for shadow. Canvas 1080 x 1920.

## Episode file

```python
from kit import *
TITLE='...'
LINES=[...]                     # see script.md
def before(t): ...              # optional, runs before every frame
SHOTS=[(tag, offset, shot, dark), ...]
FX=[(tag, offset, name, gain), ...]
```

- `offset` in beats from the start of the line. `'w3'` means the beat nearest to word 3 of that line.
- `dark` 0 to 1: 0 in the bright part, .7 for the crime, .45 to .8 while he breaks.
- A shot is `f(t,u)`: t = film time, u = seconds since the cut.
- About one cut per second. In the opening one every 1 to 2 beats, all on the beat.

## Place and hold: set once per episode

```python
SET.place=staticmethod(lambda t: street(t))
SET.actor=staticmethod(lambda t,**k: seated(470,1290,1,t,feet=('shoe','sock'),**k))
SET.face=(470,780)
```

`wide`, `close`, `laugh`, `talk` and `trust` then use them everywhere.

| Hold | Code | Details |
|---|---|---|
| Standing, one arm out | `man(470,1245,1,t,arm=1)` | see `examples/episode-barrel.py` |
| Barrel | `cast.BARREL=0` in `before` | see `examples/episode-barrel.py` |
| Strapped to a chair | `seated(...)` | feet can be shoe, sock or bare |

Anything else is drawn new. Start from `torso(br)` and `head(...)`, add `sleeve([...])` and `fist(...)`. New places: copy `room(t)` and change it. Do not force a new device into the room or the barrel.

## Shot kit (`engine/kit.py`)

`wide(label,frac,regret,**pose)` · `close(z,**pose)` · `trust` · `laugh(z)` · `talk(z)` · `clock_card(label,frac)` · `gauge_card(v)` · `history(year,draw)` · `inside_head(draw)` · `magnify(shot,draw)` · `card(draw,bg)` · `confession(ROWS,'redacted' or 'reveal')` · `vote(drawA,drawB,x)`

Pose: `mood` 0 smug to 1 broken, `mouth` smirk, grin, open, grit, sad, chew, lick, plus `look`, `blink`, `sweat` 0 to 6, `tilt`, `shake`.

Each episode needs at least: two place shots, one round lens, one sepia page, one cut-open head or diagram, one full-screen card, the POV hand.

## Sounds for FX

whoosh, pop, popb, crunch, thud, stamp, pour, rattle, drip, splash, squelch, rip, lick. Add new ones to `FXL` in `score.py`. Sound only for what is seen.

## Check before showing

- Contact sheet: is he easy to find in every frame, does each frame read in half a second?
- Captions do not cover the face or the key object. They sit at 70 % of the height.
- Nothing floats: feet, chair and barrel touch the floor.
- The hold is the same in every shot of the episode, including the vote.
