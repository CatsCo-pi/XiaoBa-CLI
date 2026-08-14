---
name: "create-homepage-visual-concepts"
description: "Brainstorm differentiated homepage design directions, write detailed image-generation prompts, generate a comparative visual proposal, and deliver it for a new visual-concept exploration request."
user-invocable: true
x-xiaoba-capability-handle: "cap_34dbf90509df43b2b96aa9d5d2bfb733"
x-xiaoba-transition-id: "transition-be96b72f-ac0f-4db9-ac35-dd8601e2a17b"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1056.jsonl#turn-1:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1056.jsonl#episode-episode:1:999bb3bc:settlement-2026-07-28T07:36:25.666Z"
---

# Homepage Visual Concept Exploration

## When to use

Use this skill for a new request to explore what a homepage could look like as a visual concept, especially when the user:

- wants design exploration without regard to implementation difficulty;
- asks to use image generation, with a detailed, suitable prompt, to produce the homepage visual; and
- wants several directions brainstormed, mainly differing in style, mode of presentation, and point of emphasis.

## Guidance

1. Treat the task as visual concept exploration rather than implementation planning.
2. Act as a professional designer and produce visual concepts first.
3. Brainstorm several clearly differentiated homepage directions. Vary the style, mode of presentation, and primary point of emphasis rather than making superficial variants.
4. Write one or more detailed, direction-appropriate image-generation prompts that capture the direction(s) being explored. Keep every prompt focused on the requested homepage and the supplied product or brand context.
5. Generate a visual proposal that lets the user compare the directions side by side.
6. Deliver the generated image file to the current chat using the available file-delivery mechanism.
7. Briefly explain how the directions differ so the user can choose one for further development. Do not present uninspected visual details as verified facts.

## Boundaries

- Keep this capability limited to homepage visual-concept exploration matching the trigger above; it is not a general website implementation, reporting, or analysis workflow.
- Do not hard-code the episode's company name, themes, number of directions, file name, or local path into future work.
- File paths are target-local. If the execution target changes, resolve the generated artifact's path again before delivery.
- Successful file delivery does not by itself establish visual quality, prompt quality, or fidelity to the request; avoid claiming those properties without direct inspection or other validation.
