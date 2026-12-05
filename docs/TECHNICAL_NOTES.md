# Technical notes

## Inspected development state

The source project is configured for Unity **2022.3.62f3**. Its recent saved changes concern XR/PICO configuration, a Unity sample scene, and AR plane updates. The project contains substantial Unity MR template and imported sample material. Those components are not presented as independently authored algorithms.

Key declared dependencies:

| Dependency | Declared version |
| --- | --- |
| Universal Render Pipeline | 14.0.12 |
| Input System | 1.14.0 |
| AR Foundation | 5.2.0 |
| XR Interaction Toolkit | 3.1.2 |
| XR Hands | 1.5.1 |
| XR Management | 4.5.1 |
| OpenXR | 1.14.3 |
| PICO Unity Integration SDK | Local folder name indicates 3.4.0; install separately |
| Unity Live Preview Plugin | Local folder name indicates 1.0.5; install separately |

The manifest also declares other packages; the complete sanitized inventory is in [project-summary.json](../evidence/project-summary.json). A dependency declaration is not proof of runtime compatibility or successful device execution.

## Reproduction prerequisites

Use Unity Hub with the stated editor and the platform support required for your chosen target. Obtain Unity packages through Package Manager and PICO packages from their official distribution. The original manifest referenced two absolute local folders. Those paths have been replaced by external-installation labels in the evidence file; it is an inventory rather than a drop-in package manifest.

The configured build scene is `Assets/Scenes/SampleScene.unity`. This release publishes counts and names extracted from that scene, not the scene or its third-party dependencies. A fresh scene must be configured separately when rebuilding a prototype from this portfolio.

## Public edition layout

```text
application/  application-facing development plan
docs/         case study, technical notes, release review
evidence/     sanitized project facts, without local paths or credentials
media/        two inspected Blender concept renders
tools/        standard-library project inspection utility
```

## Verification limits

This release was prepared through static inspection and file validation. Unity compilation, headset execution, electronics, optical response, and clinical outcomes were not tested in this release. No executable build is supplied. Planned functionality is distinguished from existing evidence throughout the README.
