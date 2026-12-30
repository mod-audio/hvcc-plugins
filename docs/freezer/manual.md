# Freezer — User Manual

Freezer, by **Jakub Velcl (Jacube)**, records one second of what you play and loops it smoothly, so a note or a chord **sustains for as long as you want** while you play on top of it. It can hold one frozen sound, stack several as layers, or keep building one on top of another.

It has one audio input and one audio output (mono), and runs on **MOD Dwarf, MOD Duo X and MOD Duo**.

## 1. Quick start

1. **Add Freezer to your pedalboard.** Connect your instrument (or an earlier plugin) to its input, and its output to the next plugin or to an audio output.

2. **Set the switch to LATCH.** This is how the plugin starts.

    ![The switch pointing to LATCH](images/switch-latch.webp)

3. **Play a chord, tap the footswitch quickly and let the chord ring.** On screen, click the footswitch. On the unit, see [Using a footswitch](#using-a-footswitch).

    ![Tap the footswitch](images/tap.webp)

    The frozen chord fades in and stays.

4. **Play over it.** DRY is the level of your direct signal, WET the level of the frozen sound.

    ![DRY and WET knobs](images/dry-wet.webp)

5. **Tap again** with a new chord to replace the frozen one.

6. **Stop it:** press and **hold** the footswitch for more than one second.

> [!IMPORTANT] Tap quickly, do not hold
> In LATCH, a press longer than a second **stops** the sound instead of freezing it. If nothing seems to happen, try a shorter tap.

<!-- -->

> [!IMPORTANT] Keep the note ringing for one second
> Freezer records what comes **after** your tap, not what you played before it. If the note stops or you mute it during that second, the silence becomes part of the loop and you hear it pulse.

## 2. The pedal

<figure class="annotated">
<div class="stage">
<img alt="The Freezer pedal" src="images/freezer-pedal.webp"/>
<span class="pin" style="--x:20.2%;--y:8.5%">1</span>
<span class="pin" style="--x:76.8%;--y:8.5%">2</span>
<span class="pin" style="--x:54.8%;--y:18.7%">3</span>
<span class="pin" style="--x:20.2%;--y:27.6%">4</span>
<span class="pin" style="--x:76.8%;--y:27.6%">5</span>
<span class="pin" style="--x:57.4%;--y:44.9%">6</span>
<span class="pin" style="--x:20.1%;--y:48.1%">7</span>
<span class="pin" style="--x:59.4%;--y:78.5%">8</span>
<span class="pin" style="--x:12.9%;--y:23.7%">9</span>
<span class="pin" style="--x:88.0%;--y:23.7%">10</span>
</div>
<figcaption>The controls on the face of the pedal.</figcaption>
</figure>

| No. | Control | What it does |
| ----- | ----- | ----- |
| <span class="num">1</span> | ATTACK | How slowly a new frozen sound fades in, up to 2 seconds. The loop has a soft start of its own, about half a second, so settings below that sound much alike. |
| <span class="num">2</span> | DECAY | How slowly a frozen sound fades out, up to 2 seconds (20 with [decay x10](#the-extra-controls)). It applies when you release in Moment mode and when a new freeze replaces an old one. |
| <span class="num">3</span> | VOL | Level of the older layers. It has no effect with LAYERS at 1. |
| <span class="num">4</span> | DRY | Level of your direct signal. It starts at maximum. |
| <span class="num">5</span> | WET | Level of the frozen sound. It starts at maximum. |
| <span class="num">6</span> | LAYERS | How many freezes sound together: 1 to 5, or ∞. See [Layers](#layers). |
| <span class="num">7</span> | MOMENT / LATCH | How the footswitch works. See [Latch and Moment](#latch-and-moment). |
| <span class="num">8</span> | Footswitch | Freezes the sound (the control is called **freeze**). |
| <span class="num">9</span> | Input | Mono audio input. |
| <span class="num">10</span> | Output | Mono audio output: direct and frozen sound together. |

## 3. Latch and Moment

```embed:latch-moment.html
```

![Latch, then Moment, as you play (illustration)](images/freezer-modes.webp)

### Latch

![The switch pointing to LATCH](images/switch-latch.webp)

| You do | Freezer does |
| ----- | ----- |
| **Quick tap** (shorter than 1 second) | Records the next second and plays it. A sound already frozen fades out, or stays as a [layer](#layers). |
| Hold for more than 1 second | Stops the frozen sound and **erases every layer**. |

The stop is quick: the sound is gone less than a second after the one-second point, even with a long DECAY. For long fade-outs, use Moment.

### Moment

![The switch pointing to MOMENT](images/switch-moment.webp)

| You do | Freezer does |
| ----- | ----- |
| Press | Records the next second and plays it as it comes in. |
| Keep holding | The sound stays. |
| Release | The sound fades out over the DECAY time. |

> [!WARNING] Moment with 2 to 5 layers
> In this version, releasing the footswitch fades out only the newest layer: **the older ones keep sounding**. In Moment mode, use LAYERS at 1 or ∞. To silence layers left sounding, switch to LATCH and hold the footswitch for more than a second.

Moving the switch while a sound is frozen does not stop it.

## 4. Layers

Turn **LAYERS** to choose how many freezes you hear, and **VOL** to set the older ones.

![LAYERS at 3, with the VOL knob](images/layers-3.webp)

![LAYERS at 1, 3 and ∞, one freeze after another (illustration)](images/freezer-layers.webp)

### 1 to 5 layers

At **1**, each new freeze replaces the one before. From **2** to **5**, the newest freezes play together: with 3, a fourth freeze pushes out the first. The older layers are quieter than the newest one. With VOL at maximum they are all equally loud; at minimum you hear only the newest.

### Infinite (∞)

![LAYERS at infinity](images/layers-infinite.webp)

Each new recording also takes in the previous frozen sound, so the sound keeps building. VOL sets how much of the old sound survives each time:

| VOL | Result |
| ----- | ----- |
| Minimum | Nothing is kept: each freeze starts clean. |
| In between | Older sounds get quieter with every new freeze and fade away. |
| Maximum | Nothing fades. The level keeps rising and can distort. |

> [!NOTE] When changes are heard
> In Latch mode, LAYERS and VOL act on the sound that is playing. In Moment mode, they act from the next time you press the footswitch.

To start again from silence, hold the footswitch for more than a second in Latch mode.

> [!WARNING] Layers add up
> Several layers are louder than one, and can distort the output. Turn WET down as you add layers, especially with ∞.

## 5. The extra controls

Four controls are not drawn on the pedal. On the pedalboard, move the pointer over Freezer and click the **settings** (gear) button.

| Control | Range (starts at) | What it does |
| ----- | ----- | ----- |
| **decay x10** | Off or on (off) | Multiplies DECAY by 10, for fades of up to 20 seconds. |
| **sample length** | 0.2 to 1 s (1 s) | How much of the recorded second is looped, counted from its start. Shorter loops fade in sooner but repeat more audibly. You can change it while a sound is frozen. |
| **speed** | 0 to 2 (1) | Playback speed of the frozen sound. It changes the pitch too. |
| **current step** | 1 to 6 (1) | Experimental: picks one of the six recordings kept in memory. |

### Speed and pitch

| speed | What you hear |
| ----- | ----- |
| 0 | No tone: the loop does not move. |
| 0.5 | One octave down. |
| 1 | The pitch you played. |
| 1.5 | A fifth up. |
| 2 | One octave up. |

Above 1, a new freeze takes longer to be heard: at 2 with a 1 second sample length, about one second.

### Current step

Freezer keeps your last **six** recordings, in steps 1 to 6. Each new freeze goes to the next step, and after 6 comes 1 again. In **Latch** mode, changing *current step* plays the recording of that step (with its layers), and your next freeze goes to the step after it. An empty step is silent. The knob does not move by itself when you freeze, and it does nothing in Moment mode.

## Using a footswitch

1. On the pedalboard, open Freezer's **settings** (gear) button.
2. Click the **assignment button** of the control **freeze**.
3. In *Assign to*, choose **Device**, and pick a footswitch.
4. Set *Mode* to match how you want to play, and save:

| You want | Freezer's switch | Footswitch *Mode* | How it works |
| ----- | ----- | ----- | ----- |
| **A new chord with each tap** | LATCH | **Momentary On** (how the dialog comes) | **Tap quickly** to freeze, tap again to replace it, hold for more than a second to stop. |
| **Simple on and off** | MOMENT | **Latching** | The first press freezes, the second fades the sound out. |
| **Sound only while your foot is down** | MOMENT | **Momentary On** | Press and hold to freeze, release to fade out. |

> [!IMPORTANT] LATCH does not go with a Latching footswitch
> The names are alike, but Freezer's LATCH needs a **Momentary On** footswitch. With a *Latching* one, the first press does not freeze anything. The second one does, but only if it comes within a second; later than that, it stops the sound.

The other controls, such as WET, LAYERS or the mode switch, can be assigned in the same way.

## 6. Starting points

Most of these come as **presets**: open Freezer's **settings** (gear) button and pick one. Then adjust by ear. Controls not listed stay as they start.

| Goal | Preset | Settings |
| ----- | ----- | ----- |
| Hold a chord and play over it | **Hold a Chord** | Latch, LAYERS 1, ATTACK and DECAY about a quarter of the way up, WET a little below DRY |
| Chords that melt into each other | **Melting Chords** | Latch, LAYERS 1, ATTACK and DECAY at maximum, decay x10 on |
| Build a chord note by note | **Note by Note** | Latch, LAYERS 5, VOL at maximum, WET about halfway |
| A cloud that keeps evolving | **Evolving Cloud** | Latch, LAYERS ∞, VOL about two thirds, WET about halfway |
| Swell while your foot is down | – | Moment, LAYERS 1, ATTACK and DECAY at maximum |
| Drone under your playing | **Octave Drone** | Latch, LAYERS 1, speed 0.5 |
| A softer octave, in front of your playing | **Octave Bed** | Latch, LAYERS 1, ATTACK and DECAY about a quarter of the way up, DRY about halfway, speed 0.5 |

## 7. Questions

### I tapped and hear nothing

Check that WET is up, and that the note was still sounding during the second **after** the tap. In Latch mode, a press longer than a second stops the sound instead of freezing. A click much shorter than a normal tap can be ignored. If *speed* is at 0, or *current step* points to an empty step, there is nothing to hear.

### The frozen sound pulses or moves

Some gentle movement is part of the effect: the loop crossfades with itself and a very slightly detuned copy is mixed in. A strong pulse usually means the recording caught the end of a note or a change of chord. Freeze again while the sound is steady.

### I cannot get a faster attack

The loop fades in over about half a second even with ATTACK at minimum. A shorter *sample length* makes it start sooner.

### The sound keeps going after I release

You are in Moment mode with 2 to 5 layers. See the warning in [Latch and Moment](#latch-and-moment).

### The output distorts

Turn WET down, use fewer layers, or lower VOL with LAYERS at ∞.

### Is the frozen sound saved with my pedalboard?

No. The controls are saved, the recordings are not: after the pedalboard is loaded again, freeze a new sound.

## 8. Specifications

| Item | Value |
| ----- | ----- |
| Author | Jakub Velcl (Jacube) |
| Audio | 1 input, 1 output |
| Devices | MOD Dwarf, MOD Duo X, MOD Duo |
| Recording | 1 second per freeze, six kept in memory |
| License | ISC |
| Version | 1.0 |

| Control | Range | Starts at |
| ----- | ----- | ----- |
| attack | 0 to 2000 ms | 100 |
| decay | 0 to 2000 ms | 100 |
| decay x10 | off, on | off |
| dry | 0 to 1 | 1 |
| wet | 0 to 1 | 1 |
| freeze | off, on | off |
| mode | LATCH, MOMENT | LATCH |
| layers number | 1 to 6 (6 is ∞) | 1 |
| layers volume (VOL) | 0 to 1 | 0.8 |
| sample length | 0.2 to 1 s | 1 |
| speed | 0 to 2 | 1 |
| current step | 1 to 6 | 1 |
