###
# Saves to a file a list of employees working at a specified position.
#
import csv
# file names
employees_file = 'it_company.csv'
position_file = 'software_engineer.txt'

# Position
job_title = 'Software Engineer'

# write selected employees to a file
with open(employees_file,'r') as file:
    content = csv.reader(file)
    with open(position_file,'w') as secFile:
        for line in content:
            if job_title in line:
                row = "".join(line)
                secFile.write(row + '\n')
