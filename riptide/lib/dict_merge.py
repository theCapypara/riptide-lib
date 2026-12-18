def dict_merge(target: dict, source: dict):
    """
    Merge the source dict into target. Like dict.update(), but recursive.

    :param target: dict that is the target for merge
    :param source: source dict
    :return: None
    """
    for key, source_val in source.items():
        if key in target and isinstance(target[key], dict) and isinstance(source_val, dict):
            dict_merge(target[key], source_val)
        else:
            target[key] = source_val
