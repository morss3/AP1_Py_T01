import json

def read_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = file.read()
        if not data.strip():
            return ""
        else:
            return data
    except FileNotFoundError:
        return None

def parse_json(data):
    try:
        return json.loads(data)
    except json.JSONDecodeError:
        return None

def validate_json(json_data):
    if not isinstance(json_data, dict):
        print("JSON is not an object")
        return False  

    for key in ["list1", "list2"]:
        if key not in json_data:
            print(f"Missing key: {key}")
            return False
        if not isinstance(json_data[key], list):
            print(f"{key} is not a list")
            return False
    if not check_movies(json_data["list1"], "list1"):
        return False
    if not check_movies(json_data["list2"], "list2"):
        return False
    return True

def check_movies(lst, list_name):
    prev_year = None
    for idx, movie in enumerate(lst):
        if not isinstance(movie, dict):
            print(f"El {idx} in {list_name} is not an object")
            return False
        if "title" not in movie or "year" not in movie:
            print(f"Movie {idx} in {list_name} is missing title or year")
            return False
        if not isinstance(movie["title"], str) or not isinstance(movie["year"], int):
            print(f"Movie {idx} in {list_name} has invalid title or year")
            return False
        # check order by year
        if prev_year is not None and movie["year"] < prev_year:
            print(f"{list_name} is not sorted by year")
            return False
        prev_year = movie["year"]
    return True

def merge(list1, list2):
    list0 = []
    i, j = 0, 0

    while i<len(list1) and j<len(list2):
        if list1[i]["year"] <= list2[j]["year"]:
            list0.append(list1[i])
            i+=1
        else:
            list0.append(list2[j])
            j+=1
    
    # add tail
    while i<len(list1):
        list0.append(list1[i])
        i+=1
    while j<len(list2):
        list0.append(list2[j])
        j+=1
    return list0


file_path="input.txt"
# read file
data = read_file(file_path)
if data is None:
    print("File not found")
elif data=="":
    print("Empty file")
else:
    # parse json
    json_data = parse_json(data)
    if json_data is None:
        print("Invalid JSON format")
        exit()
    # validate json
    if not validate_json(json_data):
        exit()
    # merge
    merged_list = merge(json_data["list1"], json_data["list2"])
    # result
    result = {"list0": merged_list}
    print(json.dumps(result))