from tardis.tardis_types import Show
from game.processed import Processed

# return true if the shows list is made up only of valid shows
def validate_shows(shows: list[str]):
    if type(shows) != list:
        return False

    valid_show = lambda s: type(s) == str and s in Show.ALL_SLUGS
    return all(valid_show(s) for s in shows)

# assuming the shows list has already been validated, returns true only if
# the story slug is a valid slug and is a story in one of the possible shows
def validate_story_slug(possible_shows: list[str], story_slug: str, processed_state: Processed):
    if type(story_slug) != str:
        return False
    
    return processed_state.find_story(story_slug, possible_shows)