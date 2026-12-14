from datasets.story_loader import load_stories
from analysis.read_counts import load_counts
from analysis.read_weights import load_weights
from datasets.slug_map import SlugMap

class Processed:
    def __init__(self):
        self.counts = load_counts()
        self.trope_weights = load_weights()
        self.stories = load_stories()
        self.slug_map = SlugMap()

    def find_story(self, story_slug: str, shows):
        for story in self.stories:
            if story.slug == story_slug and story.show in shows:
                return story
        return None

processed = Processed()