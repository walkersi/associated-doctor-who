from game.processed import processed
import random

def get_slugs_and_titles(shows):
    slugs_and_titles = {"stories": {}}
    for story in processed.stories:
        if story.show in shows:
            slugs_and_titles["stories"][story.slug] = story.title
    slugs_and_titles["random_story"] = select_random_story(shows).slug
    return slugs_and_titles

def select_random_story(shows):
    return random.choice([story for story in processed.stories if story.show in shows])