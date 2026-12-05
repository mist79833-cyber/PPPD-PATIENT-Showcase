# Case study: Peripheral Boundaries

## Context and scope

Peripheral Boundaries explores a glasses-and-ring interface for shopping situations involving dense shelves, changing light, and moving people. It accompanies the PPPD-PATIENT Unity XR development project. The context is PPPD, but the public work is a design exploration and software foundation, without clinical validation.

The narrative below was developed in the project conversation. It should be read as a scenario and set of design hypotheses, not as testimony from an identifiable participant or a report of a completed study.

## Shopping journey

| Stage | Scenario | Design response to investigate |
| --- | --- | --- |
| Plan | Choose a short list and a familiar route; allow for a shorter trip | Keep interactions simple and optional |
| Arrival | Enter a brighter, busier space and collect a cart | Preserve awareness of people and obstacles |
| Move through an aisle | Repeated packaging and nearby movement occupy the peripheral view | Investigate temporary, adjustable shading |
| Find an item | Scan shelves, read a small label, reach up or bend down | Keep the label clear and make shading easy to reverse |
| Give way | Notice a cart or another shopper and turn or stop | Restore the open view before moving |
| Checkout and exit | Queue, use a screen, pack items, and return outdoors | Allow pause, cancel, and restore throughout |

The core loop is **walk → scan → read → reach → put in cart → walk again**. The project addresses the transition between these activities rather than assuming a person needs constant shading.

## Three design requirements

1. **Adjust rather than permanently block.** A reading state may temporarily reduce side information, while movement requires an open view.
2. **Keep the target legible.** Proposed corner cues sit around the product; they should not obscure text or pretend to be a completed object-recognition system.
3. **Provide a quick return.** The proposed confirmation action clears cues and restores the view before the shopper continues.

## Proposed system

**Glasses:** investigate reversible peripheral shading and restrained near-eye corner cues. Electrochromic tint and waveguide optics are concept directions, not fabricated components or measured optical performance.

**Ring:** investigate a short swipe over a fixed cover as an input for shading, followed by confirmation. Three copper electrodes on a curved flex are proposed beneath the cover. The visual grooves are electrode separations, not a validated touch interface. Fit, sensing reliability, power, communication, and accidental input remain to be tested.

![Close-up of the proposed ring electrode arrangement](../media/Ring-touch-detail.png)

*Rendered concept; the fixed cover is lifted for explanation only.*

**XR prototype:** the existing Unity development project supplies an MR/XR foundation. Its packages, template assets, and scene edits establish a starting point; they do not demonstrate that the complete glasses-and-ring system is operational.

## Related visual studies

The project conversation also documents a shelf/foreground separation study using masking, optical-flow tracking, Blender environment work, and After Effects compositing. That work explores a visual direction. Its raw footage, identifiable bystanders, reference photographs, and complete production files are not redistributed in this release. The Unity snapshot does not establish that this processing runs live on a headset.

## Evaluation plan

Start with software state transitions and restore behavior, then assess cue placement and label-reading errors in a controlled prototype task. Ring electronics need separate bench measurements. Any later study involving people or health outcomes requires an appropriate protocol and consent process. No sample size, user success rate, or symptom improvement is asserted here.
