# Optional Spec HTML review

Read this only after the user requests HTML for the current `/flow-spec` invocation. Use [the reading-layout template](../assets/spec-review.html); copy its shell and fill its marked slots rather than redesigning each page. Resolve resources relative to this skill and outputs in the target repository. The output is a standalone HTML document for an ordinary browser, independent of any CLI or conversation-only visualization plugin.

## Content and language

- Derive the snapshot from the saved Markdown Spec or issue body. Preserve the opening scope, actual page, feature or operation headings in source order, and the rules, outcomes and feedback under each. Include its decisions, exclusions, acceptance examples, diagrams, validation boundaries and module impact.
- Use the source's artifact language for page labels and prose under the shared language policy. Keep canonical fields, status values, P<N>, code/API identifiers, and references unchanged. Missing language preferences use the normal temporary fallback, not a new persisted default.
- Build the table of contents from the source headings. Give each destination a unique, stable local ID and link directly to the named areas the reader reviews. For an older Spec, preserve its original headings and any existing review anchors. Technical details may use native `<details>`. Keep open questions visible and copy only explicit confirmation or acceptance from the source.
- Keep a supplied image or design link beside the behavior it illustrates, with a meaningful label. Resolve local assets from the view's location and preserve already shared references. If the reader lacks an asset, retain the written rule and identify the missing reference. Keep approved screen copy and voice prompts with their triggering state.
- When the saved Spec contains a text wireframe, reproduce its caption and exact drawing in the same section using `<pre class="spec-wireframe"><code>…</code></pre>`. Escape the text and preserve spaces and line breaks. On narrow screens a wide sketch scrolls within its own block. New wireframes originate in the authoritative Spec.
- Include the source, declared revision and generation time. Show the actual `Spec review` as of generation. Label pending drafts separately from effective versions in the view and navigation. Do not invent v1 or approval. Render actual Parent, Plans/legacy Plan and Acceptance relationships near the source link; metadata/navigation never replaces the complete behavior and acceptance content.
- Prefer rendered inline SVG for the existing Mermaid diagrams, using available rendering tools and checking their branches/call order against the source. Avoid adding project dependencies or a running service solely for this view. When a diagram cannot be rendered, retain its exact Mermaid source as a visible fallback and report that limitation; never label unrendered code as a successfully rendered diagram.
- Escape source text, code examples, and attribute values when converting them to HTML. Literal HTML/script examples remain inert text; only the template's navigation script executes. Do not add external network resources by default.

## Template slots

Replace every `{{...}}` slot in `assets/spec-review.html`:

| Slot | Value |
|------|-------|
| `LANG` | Effective artifact language, suitable for the HTML `lang` attribute |
| `TITLE` | Source Spec title |
| `SPEC_LABEL`, `TOC_LABEL`, `SOURCE_LABEL`, `GENERATED_LABEL` | Short labels in the artifact language |
| `SOURCE_URL` | Actual relative Markdown path, or the remote Spec's real HTTPS URL |
| `VERSION_LABEL` | Declared source version/revision, or a neutral localized source label when unknown |
| `GENERATED_AT` | Actual generation timestamp with timezone |
| `SOURCE_METADATA_HTML` | Escaped source metadata/relationship markup, or empty when absent |
| `TOC_HTML` | Links to the actual section IDs in source order |
| `BODY_HTML` | The scope and complete source content grouped under its own headings |

Use HTML escaping for textual slots, including the title and URL attribute. Only the three `*_HTML` slots contain authored markup. For example, `<section class="spec-section" id="notification-list"><h2>通知列表</h2>…</section>` can be linked from the contents. Use the source's actual language and names. Nested headings, figures, tables, code blocks and `<details>` fit the template. Resolve an issue reference such as `#101` to its tracker destination.

## Save and navigation

- Locally place the view beside its source: `spec.md` → `spec.html`, `spec-v2.md` → `spec-v2.html`. Add a reading link to the touched feature INDEX only after the file exists. Preserve frozen historical pages.
- For a remote tracker, keep the complete Spec in its issue. A local review may be saved at `.scratch/<feature-slug>/spec.html` (or the known version's matching name), with the issue as its source. Do not create a second authoritative local Spec or a local tracker index for a remote feature.
- Check an existing destination before replacing it; retain unrelated/user-authored HTML and choose an unoccupied output path or report the conflict. Reusing a view must match the intended source/version.
- GitHub issue bodies do not host this page's styles/scripts. Keep Markdown/Mermaid/native collapsible content readable there. Report a local file as a local file; never put a workstation path in an issue as if collaborators could open it.
- Add an online reading link only for an already authorized publishing route after verifying the actual deployed address and source version. Generating HTML does not authorize commits, pushes, Pages setup, a new site, or visibility changes. With no such route, deliver the local file and say online publication is not configured; do not block Spec confirmation on hosting.
- When the source later changes, refresh the view only within a request that includes HTML, or remove/mark its current-reading link as stale in touched navigation. Preserve the old file and its provenance; an existing HTML file alone is not consent to generate another.

## Verify and report

1. Read back the complete output. Check that all slots are filled, source/version and headings match, references and feedback remain with their rules, code examples are escaped, and each contents link reaches its intended section.
2. Open the standalone page when browser tooling is available. Check layout, directory navigation, collapsible details, diagrams/fallbacks, and script errors. Keep source and output files intact when preview tooling is unavailable; explicitly distinguish structural checks from an actual browser preview.
3. Report the canonical Spec reference, generated local path or verified online URL, actual validation, and any rendering/publishing limitations. Continue to the normal human Spec confirmation; HTML availability or page interactions do not imply approval.
