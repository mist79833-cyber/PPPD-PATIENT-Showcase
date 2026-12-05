# PPPD-PATIENT — Peripheral Boundaries

**A design and XR prototyping study of user-controlled peripheral viewing during everyday shopping.**

By Mist · [GitHub](https://github.com/mist79833-cyber)

This public portfolio edition brings together a Unity XR project configuration, a shopping journey study, and a proposed glasses-and-ring interaction. It was prepared separately for the Grok for Builders application. The original development repository remains private and unchanged.

![Concept render of a ring with its fixed cover lifted to reveal three proposed touch electrodes](media/Ring-touch-overview.png)

*Blender concept study. The cover is lifted only to show the electrode layout; it is intended to stay fixed in use. This is a rendered proposal, not a photograph of working hardware.*

## The design question

How could a shopper reduce distracting peripheral input temporarily while keeping a label readable, then quickly restore an open view before moving?

The project explores this question in the context of persistent postural-perceptual dizziness (PPPD). Its shopping journey is a design scenario, not a clinical dataset. No diagnosis, therapeutic benefit, patient trial, or measured symptom reduction is claimed.

## What exists today

| Workstream | Evidence | Current status |
| --- | --- | --- |
| Unity XR foundation | Unity 2022.3.62f3; XR Interaction Toolkit 3.1.2; AR Foundation 5.2.0; OpenXR 1.14.3; PICO integration dependencies | Existing configured development project, based substantially on Unity MR templates and samples |
| Scene development | A configured `SampleScene` and saved AR/plane-related changes | Static source inspection only in this public edition; no fresh device build or headset test |
| Shopping interaction | Approach → pause and read → confirm and move | Documented design proposal |
| Ring input | Three proposed capacitive electrodes under a fixed cover | Blender model and renders; sensing performance and electronics are unverified |
| Glasses concept | Adjustable peripheral shading and label-corner cues | Concept; electrochromic hardware and near-eye optics are not implemented here |
| Grok integration | A concrete development and feedback plan | Planned; no Grok API integration is claimed |

## A short walkthrough

1. **Approach:** keep the view open to notice people, carts, and the shelf.
2. **Pause and read:** propose a ring swipe to adjust side shading, with four corner cues framing the item rather than covering its label.
3. **Confirm and move:** propose a tap to confirm, fade the cues, and restore the open view before walking.

The scenario alternates between navigating an aisle and reading products. It also includes giving way, pausing, and ending a trip early. See the [case study](docs/CASE_STUDY.md) for the design reasoning and [technical notes](docs/TECHNICAL_NOTES.md) for implementation boundaries.

## Explore this repository

- [Case study and interaction requirements](docs/CASE_STUDY.md)
- [Technical evidence and reproduction prerequisites](docs/TECHNICAL_NOTES.md)
- [Grok for Builders development plan](application/GROK_BUILDERS.md)
- [Public release review and exclusions](docs/PUBLIC_RELEASE_REVIEW.md)
- [Media provenance and third-party boundaries](THIRD_PARTY_NOTICES.md)

## Reviewing and reproducing the work

The documents and images can be reviewed directly on GitHub. `evidence/` contains a sanitized dependency inventory, editor version, and a scene summary generated from the existing project. `tools/inspect_project.py` regenerates that inventory from a local Unity project using Python 3 and the standard library.

```sh
python tools/inspect_project.py /path/to/local-unity-project --output /path/to/report.json
```

This portfolio is a curated copy, **not a standalone runnable Unity project**. Unity templates, imported sample assets, SDK binaries, fonts, private source history, and raw footage are excluded. To recreate the development environment, use the editor version and official dependency versions in the technical notes, install the PICO integrations separately, and configure a suitable scene. The exact original scene cannot be restored from this repository alone.

## Next development milestones

- Implement a reversible peripheral-view state controller and a label-cue prototype.
- Record a software demonstration with explicit state transitions and restore behavior.
- Prototype and measure ring-input latency, false activations, and fit before claiming hardware operation.
- Measure label-reading errors and field-of-view tradeoffs in an appropriately planned evaluation; do not infer clinical benefit from a design render.
- Use Grok for bounded implementation work, debugging, documentation, and reproducible feedback, as described in the application plan.

## Scope and reuse

This is an early research and design prototype, not a medical device or clinical treatment. Repository visibility provides access for review; no blanket open-source license is granted. See [NOTICE.md](NOTICE.md).
