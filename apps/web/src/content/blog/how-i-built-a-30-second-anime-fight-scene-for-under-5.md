---
title: "How I Built a 30-Second Anime Fight Scene for Under $5"
subtitle: "From broken reference videos to a stick-figure trick that kept Monday looking like Monday"
date: "Dec 30, 2026"
summary: "While making Blood Moon Causeway, reference-video alignment kept breaking Monday's art style and dropping fast fight moves. Pairing ComfyUI and Wan 2.2 on a rented GPU ($1.92) with Gemini Omni (~$2.36), one painted backdrop, and a $0.10 score track turned a three-second martial arts clip into a 30-second looping fight and a 20-second character intro."
cover: "blog/hybrid-anime-fight/cover-monday-shockwave.webp"
coverThumb: "films/monday-daylight-witch-intro-poster.webp"
coverAspect: "16 / 9"
tags: ["Monday", "Character Intro", "Action", "Making-Of"]
relatedFilmHref: "/films/?film=monday-daylight-witch-intro"
relatedFilmLabel: "Watch Monday: The Daylight Witch (0:20) →"
relatedGalleryHref: "/characters/monday/"
relatedGalleryLabel: "Monday Character Profile →"
featured: true
order: 3
---

Here is the finished 20-second character intro for Monday, the Daylight Witch. The fight started from a three-second martial arts video on Pexels, a $1.92 rented GPU session, and roughly $2.50 in video, image, music, and voice API calls (about $4.43 total).

<figure class="blog-video-wrap">
<div class="blog-video">
<button type="button" class="theater-poster-btn" data-blog-yt="WUWdxypkbk4" aria-label="Play Monday — The Daylight Witch Character Intro (0:20)">
<img src="/media/films/monday-daylight-witch-intro-poster.webp" alt="Monday in her witch hat and round glasses firing a magenta shockwave across a moonlit gothic courtyard" loading="eager" decoding="async" />
<span class="play-overlay"><span class="play-icon" aria-hidden="true">▶</span></span>
</button>
</div>
<figcaption>Monday — The Daylight Witch (0:20) · Character Intro PV · click to play via YouTube · <a href="/films/?film=monday-daylight-witch-intro">Open in Films</a> · <a href="https://youtu.be/WUWdxypkbk4" target="_blank" rel="noopener noreferrer">YouTube ↗</a> · <a href="/characters/monday/">Monday's Profile</a></figcaption>
</figure>

## 1. Where the Short Film Got Stuck

I am working on *Blood Moon Causeway*, a gothic short starring Monday (round wire glasses, brass-badged witch hat, severe night blindness), her floating tuxedo kitten Kopi, giant stitched tabby Horlicks, and a 9-meter Rat Ogre with a wooden morningstar.

Quiet dialogue shots gave me very little trouble. Fast fighting was another story. In the Rat Ogre duel, putting all three heroes and a giant boss inside one three-second clip overloaded Gemini Omni. Bodies froze in mid-air, weapons locked up, and Kopi kept popping to different corners of the room. I ended up cutting the whole duel into 0.65-to-0.80-second flashes showing only one or two figures at a time.

Feeding Omni a reference video helped only halfway. On loose motion reference (`--video-reference`), Monday kept her ink lines and glasses, but the generator dropped kicks or flipped them backwards. On strict video-to-video alignment (`--video`), the timing held, right up until the source clip's look bled straight into the shot. On the slide-turn (`17_t42`), Monday picked up soft painterly shading from an older *Mononoke*-style clip, lost her glasses, swapped her plaid shirt for a plain robe, and dropped Kopi straight onto the mud next to a purple glitch block.

<figure class="story-plate story-plate--wide" data-lightbox-src="/media/blog/hybrid-anime-fight/gif-01-style-bleed.gif" data-lightbox-title="Reference-Video Style Bleed" data-lightbox-desc="Strict alignment leaked the source clip's soft brushwork and erased Monday's glasses (left), compared with the later gothic redo (right).">
  <img src="/media/blog/hybrid-anime-fight/gif-01-style-bleed.gif" alt="Side-by-side looping GIF comparing the soft painterly style bleed with missing glasses against the crisp redesigned slide turn" loading="lazy" decoding="async" />
  <figcaption>Strict alignment leaked the source clip's soft brushwork and erased Monday's glasses (left), compared with the later gothic redo (right).</figcaption>
</figure>

I wanted faster kicks and turns without losing Monday's design.

## 2. How Other People Handle Pose-Locked Video

After a night of digging around forums and GitHub repos, the pattern was clear: longer prompts stop helping once motion gets complicated. People separate the *movement* from the *drawing* using a few open-source tools.

[DWPose](https://github.com/IDEA-Research/DWPose) and OpenPose watch a regular video and output a stick-figure skeleton of the joints on a black background. There is no face, hair, or clothing left for the generator to copy. [Depth Anything V2](https://github.com/DepthAnything/Depth-Anything-V2) goes a step further by turning each frame into a grayscale distance silhouette so limbs keep their front-to-back order.

To actually animate a character over those guides, people feed both the guide video and one character image into an open-weight model like Alibaba's [Wan 2.2 VACE Fun A14B](https://huggingface.co/alibaba-pai/Wan2.2-VACE-Fun-A14B) (repackaged for easier use at [Comfy-Org/Wan_2.2_ComfyUI_Repackaged](https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged)).

You do not need copyrighted anime clips to drive it. Free motion sources include Adobe's 3D animation library [Mixamo](https://www.mixamo.com/), Creative Commons films from [Blender Studio](https://studio.blender.org/films/) like *Sintel*, and royalty-free studio footage on [Pexels](https://www.pexels.com/video/man-practicing-martial-arts-7045154/).

There were two catches before I even started. Hand-drawn thin stick figures tend to confuse pose detectors, and those detectors only know human bodies. Horlicks, Kopi, and the Rat Ogre stayed inside Gemini Omni. This setup was strictly for Monday's solo human fighting.

## 3. What ComfyUI Is (and Where I Stopped Using It)

[ComfyUI](https://github.com/Comfy-Org/ComfyUI) is a visual flowchart for running open-source image and video models. Rather than using a single chat box, you wire together separate steps: load an image, load a clip, trace the skeleton, run the model, save an MP4. That makes it easy to inspect a broken skeleton before wasting GPU time rendering over it.

I did not move my whole short film into ComfyUI. Keeping each tool on the one part it handles best saved a lot of headaches.

<table class="blog-table">
<thead>
<tr><th>Task</th><th>Tool</th><th>Reason</th></tr>
</thead>
<tbody>
<tr><td>Character sheets and backgrounds</td><td>Nano Banana 3 + Pillow</td><td>Keeps multi-view outfits consistent without training custom models.</td></tr>
<tr><td>Cats, monsters, sound, final lighting</td><td>Gemini Omni 1.2 Flash</td><td>Handles non-human bodies, moving cameras, and crisp sound effects.</td></tr>
<tr><td>Fast human fight moves</td><td>ComfyUI + Wan 2.2 Fun VACE</td><td>Locks dodges and spinning kicks directly to real martial arts timing.</td></tr>
<tr><td>Editing, music sync, captions</td><td>Python + FFmpeg</td><td>Frame-accurate cuts, loops, and volume ducking I can re-run anytime.</td></tr>
</tbody>
</table>

If you want to poke around Wan 2.2 yourself, start with the [ComfyUI Wan 2.2 Examples page](https://comfyanonymous.github.io/ComfyUI_examples/wan22/) and the [Comfy-Org workflow templates](https://github.com/Comfy-Org/workflow_templates).

## 4. The Six Steps

<table class="blog-table">
<thead>
<tr><th>Step</th><th>Input</th><th>Output</th></tr>
</thead>
<tbody>
<tr><td>1. Pick motion</td><td>Pexels 7045154 martial arts clip, sped up 1.4x</td><td>81-frame solo combo clip (3.375s, silent)</td></tr>
<tr><td>2. Extract joints</td><td>ComfyUI OpenPose body-only node</td><td>Stick-figure guide video on black</td></tr>
<tr><td>3. Prep character</td><td>Single 3/4 action pose from Monday sheet</td><td>Clean pose on flat slate background</td></tr>
<tr><td>4. Generate draft</td><td>Wan 2.2 Fun VACE (20 steps, no LoRA)</td><td>Pose-locked Monday animation draft</td></tr>
<tr><td>5. Polish &amp; extend</td><td>Gemini Omni V2V + gothic courtyard plate</td><td>720p clip with camera pan, SFX, extended to 30s</td></tr>
<tr><td>6. Local finish</td><td>Python + FFmpeg + locked TTS voice</td><td>20.42s speed-ramped PV with VO, score drop, subtitles</td></tr>
</tbody>
</table>

First I hunted for a clean source clip. I pulled down Blender's *Sintel*, *HERO*, *Agent 327*, and *Charge*, along with a few Pexels videos. Western shorts mostly cut every second or sat in dark backlit rooms, and one Pexels gym clip had bystanders cluttering the background. A bright solo clip on [Pexels (7045154)](https://www.pexels.com/video/man-practicing-martial-arts-7045154/) worked right away: deep duck-dodge, high axe kick, crescent kick, and a jumping 360-degree spin kick. I sped it up 1.4x and trimmed it to 81 frames (3.375 seconds).

Next, ComfyUI's [controlnet_aux](https://github.com/Fannovel16/comfyui_controlnet_aux) turned that fighter into a plain stick figure on black.

Then I prepped Monday's reference. Multi-panel turnaround sheets bleed labels and divider lines into generated video, so I cropped a single 3/4 action pose and flooded the background to one flat dark slate color.

From there, Wan 2.2 animated that Monday pose directly over the moving stick figure. I trimmed the winning three-second draft, sent it to Gemini Omni along with a painted gothic courtyard backdrop, asked for a tracking camera and pure sound effects (no music), and extended it three times until it hit Omni's 30-second cap. Everything after that ran locally in Python and FFmpeg.

## 5. Hardware, Model Options, and the Bill

My laptop has an RTX 4060 with 8 GB of VRAM. That handles the stick-figure step and smaller models, but a 14-billion-parameter video model like Wan 2.2 overflows into system RAM and crawls along at 10 to 20+ minutes per clip.

I rented a single A100 (80 GB) on [RunPod](https://www.runpod.io/) at $2.19/hr, downloaded the official ComfyUI container and roughly 44 GB of weights from Hugging Face in about three minutes, ran all five tests, pulled the videos home, and deleted the pod right after so billing returned to $0/hr. ([Vast.ai](https://vast.ai/) can be cheaper per hour if you watch storage fees on stopped machines, and [Modal](https://modal.com/) makes sense once you want automated batch runs.)

Inside Wan 2.2 I tested two levers. Adding the [LightX2V](https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged) 4-step accelerator got each draft done in about 90 seconds (roughly $0.05/clip), which was great for checking seeds and framing, though it left a faint ghostly smear on Monday's spinning cloak. Switching it off for a full 20-step render took close to 8 minutes (about $0.29/clip), cleared out the smear, and tightened her ink outlines. The second lever was swapping the stick figure (`OpenPose`) for a grayscale distance map (`Depth`), which ran at the same speed and broke in a way worth showing below.

<table class="blog-table">
<thead>
<tr><th>Item</th><th>Usage</th><th>Est. Cost</th></tr>
</thead>
<tbody>
<tr><td>RunPod A100-SXM4-80GB (Secure, deleted)</td><td>~51 min ($1.91 GPU + $0.01 temp disk, exact bill)</td><td>$1.92</td></tr>
<tr><td>Gemini Omni 1.2 Flash (360p test, EXP-06)</td><td>3s output (~$0.023/s)</td><td>~$0.07</td></tr>
<tr><td>Gemini Omni 1.2 Flash (720p polish + 30s chain)</td><td>33s generated across 5 clips (~$0.070/s)</td><td>~$2.29</td></tr>
<tr><td>Lyria 4 score track (reused from earlier session)</td><td>1 track ($0.10/request)</td><td>$0.10</td></tr>
<tr><td>Gothic courtyard plate (Nano Banana 3, 2K)</td><td>1 image ($0.0504/image)</td><td>~$0.05</td></tr>
<tr><td>Monday voiceover (Gemini 3.8 Flash TTS)</td><td>3 lines, ~7.6s audio (intro rate)</td><td>&lt;$0.01</td></tr>
<tr><td>Stick-figure prep, local edits, VO mix, subtitles</td><td>Home PC + FFmpeg + Pillow</td><td>$0.00</td></tr>
<tr><td><strong>Total (all runs, incl. skipped EXP-06 &amp; 07a)</strong></td><td></td><td><strong>~$4.43</strong></td></tr>
</tbody>
</table>

My RunPod spending cap was $10. The API figures above are estimated from Google's Dec 2026 published output rates (text/image input tokens add a few pennies, and skipping the two extra test renders brings the winning 30-second path down to about $4.01). The Lyria 4 track was generated once during an earlier *Blood Moon Causeway* session and reused here.

## 6. Four Screens Side by Side

Reading top-left to bottom-right: the raw martial arts video ([Pexels 7045154](https://www.pexels.com/video/man-practicing-martial-arts-7045154/), RDNE Stock project), the OpenPose stick figure, the initial 20-step Wan 2.2 draft (silent), and the final Omni shot with the rose-window courtyard, moving camera, magenta shockwave, and 48 kHz sound effects.

<figure class="story-plate story-plate--wide" data-lightbox-src="/media/blog/hybrid-anime-fight/gif-02-four-stage.gif" data-lightbox-title="Four-Stage Hybrid Pipeline" data-lightbox-desc="Raw footage, OpenPose stick figure, ComfyUI Wan 2.2 draft, and final Gemini Omni shot running in sync.">
  <img src="/media/blog/hybrid-anime-fight/gif-02-four-stage.gif" alt="Four-screen animation showing raw martial arts video, OpenPose stick figure, Wan 2.2 initial render, and final polished Monday anime shot" loading="lazy" decoding="async" />
  <figcaption>Raw footage, stick figure, ComfyUI draft, and final Gemini Omni shot running in sync.</figcaption>
</figure>

## 7. What Went Wrong (and What Actually Worked)

The funniest failure came from the depth-map test. Because a grayscale depth map carries the source actor's 3D shape, the male martial artist's broad shoulders and head volume overwrote Monday's silhouette. Her hat brim disappeared, her glasses disappeared, and the model handed me a muscular guy wearing her striped thigh-highs, complete with the potted plant from the corner of the Pexels room. Rerunning at 20 steps brought back her glasses and face, though the brim stayed chopped off. Whenever the reference actor has a different build or hat than your character, stick with OpenPose.

Earlier during setup, a tiny 30-pixel sliver of white pillar along the right edge of the Pexels frame also broke half the depth map. The estimator treated the bright pillar as "closest object" and crushed the fighter into flat dark grey. Cropping 80 pixels off the right edge fixed every frame.

One quirk on the Omni handoff saved me a wasted step. Chaining `ComfyUI -> Omni 360p -> Omni 720p` inherited a stiff 0.6-second pause at the beginning. Sending the 20-step ComfyUI clip straight into 720p Omni removed the pause, woke up the camera parallax, and put a glowing magenta ring across the wet flagstones on the final spin kick. Even though the OpenPose detector dropped one leg on the high axe kick, Wan 2.2 guessed the missing arc cleanly from the neighboring frames.

<figure class="story-plate story-plate--wide" data-lightbox-src="/media/blog/hybrid-anime-fight/gif-03-depth-fail.gif" data-lightbox-title="OpenPose vs. Depth Mismatch" data-lightbox-desc="Raw clip (left), OpenPose Monday (center), and Depth Monday (right), which kept both the male actor's build and the potted plant.">
  <img src="/media/blog/hybrid-anime-fight/gif-03-depth-fail.gif" alt="Three-way comparison showing raw martial arts clip, clean OpenPose Monday render, and Depth test replacing Monday's silhouette with a muscular build" loading="lazy" decoding="async" />
  <figcaption>Raw clip (left), OpenPose Monday (center), and Depth Monday (right), which kept both the male actor's build and the potted plant.</figcaption>
</figure>

From that three-second base, I ran three extensions inside Omni (`+10s`, `+10s`, `+7s`) to reach the 30-second maximum: crescent kicks, a backflip across the rose window, a petal-trailing spin kick, a crater slam, and a slide back into her opening crouch so it loops cleanly.

## 8. The Post-Processing

Raw 30-second output still dragged in spots, with 1-second pauses right where the extensions stitched together. I handled the cleanup locally in Python and FFmpeg for $0.

I sped up the connecting moves between `1.45x` and `2.05x`, tightening 30 seconds down to 20.42 seconds. On three big shapes (the rose-window backflip, the crater slam, and the final petal arc), I slowed things down slightly (`0.78x` to `0.82x`) so the poses read. Right before the slam at `0:14.04`, the audio drops to 120 milliseconds of dead silence, followed by two high-contrast flash frames (dark ink, then cream with a crimson border) and a 3-frame freeze. I lined up a guitar-and-taiko track (`lyria-4`) so the heavy drop hits right on that flash.

For dialogue, I used Monday's locked voice from *Curfew on Cobblestone Street v2* (`gemini-3.8-flash-tts`) for three dry lines: *"Monday. The Daylight Witch."*, *"Severe night blindness. Bad hour for a courtyard."*, and *"Let's get this over with."* The music and sound effects duck smoothly whenever she speaks.

On screen, I tried floating info cards with a portrait thumbnail and cut them right away; they pulled attention off the fighting. All that stayed was an opening lower-third, a small top-left tag with a soft dark fade behind it so it reads over the bright stone arch, a closing title, and a faint `lore.nogoo9.xyz` watermark. I exported both a toggleable `.srt` track for web players and a burned-in serif caption version for social feeds.

<figure class="story-plate story-plate--wide" data-lightbox-src="/media/blog/hybrid-anime-fight/gif-04-impact-flash.gif" data-lightbox-title="Impact Flash &amp; Freeze" data-lightbox-desc="The 120ms silence pocket, two-frame flash, and three-frame freeze at 0:14.04.">
  <img src="/media/blog/hybrid-anime-fight/gif-04-impact-flash.gif" alt="Short loop of Monday dropping into a shockwave slam with a two-frame high-contrast impact flash and three-frame freeze" loading="lazy" decoding="async" />
  <figcaption>The 120ms silence pocket, two-frame flash, and three-frame freeze at 0:14.04.</figcaption>
</figure>

## 9. Links and Next Test

<a class="blog-cta" href="/films/?film=monday-daylight-witch-intro">
<img src="/media/films/monday-daylight-witch-intro-poster.webp" alt="Monday — The Daylight Witch Character Intro poster" loading="lazy" decoding="async" />
<span>
<span class="blog-cta__eyebrow">Short Film · Character Intro</span>
<span class="blog-cta__title">Monday — The Daylight Witch (0:20)</span>
<span class="blog-cta__desc">Finished cut with English captions, linked from Monday's character sheet and model turnarounds.</span>
</span>
<span class="btn btn-primary btn-sm">Open Short Film →</span>
</a>

I wrote the working scripts and gotchas down into a reusable agent skill so I do not forget half of this next month. Once it is pushed to the repo, you can install it via [skills.sh](https://skills.sh/):

```sh
npx skills add nogoo9/lore --skill hybrid-anime-action-pipeline
```

Next test, whenever I revisit it, is running a female martial arts clip through the depth map to see if matched proportions keep Monday's hat intact, plus trying `wan2.2_animate_14B`.

*Motion reference credits: [Pexels 7045154](https://www.pexels.com/video/man-practicing-martial-arts-7045154/) (RDNE Stock project) and [Pexels 6005335](https://www.pexels.com/video/girls-doing-taekwondo-6005335/) (olia danilevich).*

~ eterna2
