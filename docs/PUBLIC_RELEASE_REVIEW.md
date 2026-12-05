# Public release review

Review date: 2026-12-05.

## Scope

The current tracked working tree of the private Unity project was inspected: **1,453 files**, approximately **106.88 MB**. The original Git history is not included in this independent public repository. Local caches, editor preferences, and untracked content are not part of the public selection.

## Findings and treatment

| Finding | Treatment |
| --- | --- |
| Two absolute local SDK paths in the package manifest and lockfile | Original files excluded; sanitized dependency inventory generated |
| Signing/password/cloud fields in Unity project settings | Reviewed matches were empty or template defaults; original settings excluded |
| Unity MR templates, imported XR samples, fonts, shaders, and onboarding media | Excluded rather than grant an unsupported blanket redistribution license |
| Research pages containing reference photography, source links, or real people | Excluded; a newly written scenario summary is used |
| Blender ring renders | Two project renders included and visually reviewed; no people, private UI, or source-model metadata |
| Git author history and local environment files | Not copied into the new public repository |

Pattern checks did not find matching private-key blocks, common GitHub/AWS/OpenAI-style token formats, or contact emails in the inspected text files. This is a bounded static review, not a guarantee that every possible secret format was detected. Binary files from the Unity source are excluded from the public selection.

## Publication boundary

Only the contents of this curated public directory are intended for publication. A separate local-only review directory holds the audit and original tracked snapshot. The original local project and private repositories remain unchanged. The public edition is not a complete runnable Unity project and does not redistribute raw participant or health data.
