from pyresparse import ResumeParser
import os
import json
resume_folder='resumes/'
parse_resumes=[]
for files_name in os.listdir(resume_floder):
if file_name.endswith('.pdf')or file_name.endswith('.docx'):
file_path=os.path.join(resume_folder,file_name)
data=ResumePatser(file_path).get_extractrd_data()
parsed_resumes.append(data)
with open('parses_resumes.json','w') as json_file:
json.dump(parsed_resumes,json_file,indent=4)
print("Resume parsing completed.Data save in parsed_resumes.json");