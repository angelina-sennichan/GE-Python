import os

def scan_directory(path):
    all_files = []
    
    # os.listdir gets all files or folders in the current path 
    for item in os.listdir(path):
        full_path = os.path.join(path, item)

        # check if item is a folder
        if os.path.isdir(full_path):
            all_files.extend(scan_directory(full_path))
        else:
            # if it is a file, add to list
            all_files.append(full_path)

    return all_files

files = scan_directory("C:/Users/260016571/Documents/Basic Python Programs")
print(files)
