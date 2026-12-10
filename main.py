story = "The Friday-night deploy looked fine until the logs went silent, and the only backup was the one I had deleted by accident in the wrong directory — while production was still writing to it."

with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(story)
