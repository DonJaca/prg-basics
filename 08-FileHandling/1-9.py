import csv
job_title = 'Software Engineer'
def f(name):
    with open(name,'r') as file:
        content = csv.reader(file)
        for line in content:
            if job_title in line:
                print(line)
    return content

###
# Prints employees employed in a specified position.
#

# Employee List
file_name = 'it_company.csv'
file = f(file_name)
print(file)
# Position
job_title = 'Software Engineer'

