# API Specification
JSON exchanged over HTTP(S).

## Key Data Structures

**Translated slug**
Localisation of a tardisguide API-level slug to English. This offers extensibility to other languages in the future.

*In titles-only context:*
```json
{"slug-id": "Localised Name"}
```

*In general context, where slugs may refer to e.g. a trope or a character:*
```json
{
    "tropes": {
        "slug-id": "Localised Name"
        **...**
    } **... etc**
}
```

## Endpoints
**GUESS Endpoint** - given the enabled shows, the target, and a guess, calculate similarity.
*GET /api/v1/guess?shows=...&target=...&guess=...*
- Where shows is a comma separated list of show ids, e.g. 'new-who'.
- Where target is the slug of the story it is trying to guess.
- Where guess is the slug of the user's guess.
- Server errors *404* if any of show, target, or guess slugs do not exist.
- Server errors *404* if either of target or guess slugs do not exist given the show constraints.
- Server returns a set of fields that match with their associated weightings, and an overall similarity score (that is not percent-corrected).
```json
{
    "characters": {
        "clara-oswald": {
            "name": "Clara Oswald",
            "score": 0.95
        }
    },
    "writers": { **... writers** },
    "similarity_score": 17.23
}
```

**SETUP Endpoint** - given enabled shows, get all the stories.
*GET /api/v1/start?shows=...*
- Where shows is a comma separated list of show ids, e.g. 'new-who'.
- Server errors *404* if any of show, target, or guess slugs do not exist.
- Server returns a JSON Object in the form below, where stories enumerates all localised slugs for the given shows, and random_story is a randomly picked story from that set.
- In future, this endpoint may support locale specification (i.e. which language to serve the mappings for), and may provide a "daily_story" slug that the client may use depending on gamemode.
```json
{
    "random_story": "a-christmas-carol",
    "stories": [
        {"world-war-three": "World War Three"},
        {"a-christmas-carol": "A Christmas Carol"},
        {"empire-of-death-tv": "Empire Of Death"},
        {"flatline": "Flatline"} ***... etc***
    ]
}
```