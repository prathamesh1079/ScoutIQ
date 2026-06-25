def safe_get(
    data,
    key,
    default=None
):
    return data.get(
        key,
        default
    )