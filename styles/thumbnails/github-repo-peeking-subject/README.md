# GitHub Repo Proof + Peeking Subject thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `github-repo-peeking-subject` |
| Label | GitHub Repo Proof + Peeking Subject |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![GitHub Repo Proof + Peeking Subject reference](reference.jpg)

`reference.jpg` is CyberFlow's YouTube thumbnail for ["How to Reverse Engineer ANYTHING (Full Guide)"](https://www.youtube.com/watch?v=DiEJJLDwgf4), saved at 1280×720 from the same artwork as the feed still. It is a layout reference only: the character, the repo, and the line are not Harnoor's to reuse. The feed still had a 9:58 duration badge; the saved reference has none. Generated thumbnails must never include that mark or any other player chrome.

## When it fits

Use when the video is about a GitHub repo and the proof is the repo page itself: the path, the stars, and the forks. A subject peeks up from the bottom edge and looks at that proof. Skip it for a video with no repo to show.

Triggers: `github-repo-peeking-subject`, GitHub Repo Proof + Peeking Subject, github repo thumbnail, peeking subject, "github/reverse-engineer" layout.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | A bright white GitHub repo page: file tree on the left, topics and sidebar on the right. |
| Headline | Huge bold black sans repo path across the top, with a red underline. The reference reads "github/reverse-engineer". |
| Stats | A stars and forks strip directly under the headline. The reference reads "419k stars" and "105k forks". Check the real counts before using any number. |
| Face | A head peeking up from the bottom edge, looking upward at the headline and the stats. The reference uses an anime character. |
| Colour | Black type, red underline, white page, one gold star. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#111111`, about 72–96 px so the repo path fits |
| Underline | Red stroke under the repo path, about `#FF0000` |
| Stats | Poppins Bold, secondary band 48–64 px, dark gray |
| Field | White GitHub page |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** replace the peeking anime character with Harnoor's own face, peeking up from the bottom edge and looking upward at the repo title. Use [harnoor-faces](../harnoor-faces/). Start with `Looking Up - Black Puffer - Kitchen.jpg` or `Raised Brow - Beige Shirt - Studio.png`. Don't mirror. Never paste the character or any face from `reference.jpg`.
- **Repo page:** the real repo his video is about, with its real path, stars, and forks. Don't reuse "github/reverse-engineer", "419k stars", or "105k forks" unless that is his repo and those counts are current.
- **Check:** the repo path, the stats, and his upward look should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the peeking face is Harnoor's, from `styles/thumbnails/harnoor-faces/`, looking upward at the repo title.
3. Use the real GitHub repo page as the backdrop.
4. Set the repo path as a huge bold black headline across the top, with a red underline.
5. Put the checked stars and forks strip directly under the headline.
6. Crop Harnoor so only the top of his head and eyes peek in from the bottom edge.
7. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
