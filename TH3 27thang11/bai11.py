dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"b": 5, "c": 10, "d": 7}

new_dict = dict1.copy()   
print(dict2.items())

for key, value in dict2.items():
    if key in new_dict:
        new_dict[key] += value
    else:
        new_dict[key] = value

print(new_dict)
