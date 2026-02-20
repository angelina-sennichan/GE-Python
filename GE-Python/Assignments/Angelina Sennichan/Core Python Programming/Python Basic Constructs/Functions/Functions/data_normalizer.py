def normalize_names(name_list):
    normalized = []
    for name in name_list:
        normalized.append(name.strip().lower())
    return normalized

names = [" John ", "MARY", " Alex "]
result = normalize_names(names)
print(result)
