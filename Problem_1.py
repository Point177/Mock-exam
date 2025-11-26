def merge_user_logs(log1: dict, log2: dict) -> str:
    
    united_logs = {}

    for user1 in log1:
        united_logs[user1] = united_logs.get(user1,0)+ log1.get(user1)
    for user2 in log2:
        united_logs[user2] = united_logs.get(user2, 0)+ log2.get(user2)
    
    if united_logs:
        maximum = max(united_logs, key=lambda x: united_logs[x])
        return f"jami: {united_logs}\nOutput: '{maximum}'"
    else:
        return 

log1 = {"aziz": 5, "laylo": 3, "jasur": 2}
log2 = {"jasur": 4, "aziz": 1, "madina": 7}

print(merge_user_logs(log1,log2))
# jami: {"aziz": 6, "laylo": 3, "jasur": 6, "madina": 7}
# Output: "madina"

print(merge_user_logs({}, {}))
# None
