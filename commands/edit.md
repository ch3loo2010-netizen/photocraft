---
description: Edit an image in PhotoCraft from a plain-language instruction
argument-hint: <image path> <what to do, e.g. "brighten, warm it up and crop to 4:5">
---
Use the photocraft skill to edit an image. Request: $ARGUMENTS

1. Open the image with `doc_open` and show the user a `render_preview` of it. Summarise its size, mode and layers from `doc_inspect`.
2. Turn the request into concrete PhotoCraft commands. Confirm each id and its params with `command_list`. Work on a duplicate (`image.duplicate`) when an edit is destructive or experimental.
3. Apply the edits step by step, checking with `render_preview` after each significant change.
4. Create `photocraft-out/` if it does not exist (PhotoCraft does not create folders), then export the result into it. Keep the original format unless the user asked for another one, and name it `<name>-edited.<ext>`. Also save a `.pcraft` copy if the document has several layers.
5. Report what you changed (command, key parameters), where the output is, and how to undo or tweak it.
