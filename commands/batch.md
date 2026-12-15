---
description: Apply the same PhotoCraft edits to every image in a folder
argument-hint: <folder> <edits to apply> [output format]
---
Delegate to the `photocraft-batch` agent with this request: $ARGUMENTS

Before delegating, make sure the edits are concrete, for example "auto tone, smart sharpen amount 80 radius 1, resize to 2048px long edge, export JPEG quality 85". If the request is vague, ask the user one clarifying question first. When the agent finishes, give the user its summary.
