import json,csv
def read_txt(file_path):
    with open(file_path, 'r') as f:
        #content = f.read()
        content = f.readlines()
    return content

def write_txt(file_path,content):
    with open(file_path,'a') as f:
        f.write(content)

def read_json(file_path):
    with open(file_path,'r') as f:
        users=json.loads(f.read())
    return users

def write_to_json(file_path,new_users):
    with open(file_path,'w') as f:
        json.dump(new_users,f)

def read_csv(file_path):
    with open(file_path,'r') as f:
        reader=csv.DictReader(f)
        for row in reader:
            print(row['name']+"\t"+row['age'])

def write_to_csv(file_path, field_names,new_user_details):
    with open(file_path,'a',newline="") as f:
        writer=csv.DictWriter(f,fieldnames=field_names)
        writer.writerow(new_user_details)
        