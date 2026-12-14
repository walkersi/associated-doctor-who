def hint(shared_attributes, already_hinted):
    highest = (None, 0, None)
    for key in shared_attributes:
        for attribute in shared_attributes[key]:
             if attribute[1] > highest[2] and attribute[0] not in already_hinted:
                # save the key (like "Character"), the specific attribute (like "Clara Oswald") and the score.
                 highest = (key, attribute[0], attribute[1])
    if highest[2] == 0:
        return {}
    else:
        return {"attribute_type": highest[0], "attribute": highest[1], "score": highest[2]}