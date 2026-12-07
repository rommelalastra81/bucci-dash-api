def get_user(user_id: int) -> dict[str, int] | set[str]:
    if user_id == 1:
        return {"rommel"}
    if user_id == 2:
        return {"doucel"}
    return {"user_id": user_id}
