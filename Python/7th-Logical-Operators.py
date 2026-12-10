#Logical Operators(and,or)

#Conditions are both true
is_he_12th_pass=True
is_he_10th_pass=True
CollegeQualified=is_he_12th_pass and is_he_10th_pass
print(CollegeQualified)

#Conditions are true and false
is_he_12th_pass=True
is_he_10th_pass=True
is_he_8th_pass=False
CollegeQualified=is_he_12th_pass and is_he_10th_pass and is_he_8th_pass
print(CollegeQualified)

#Conditions are true false
is_he_10th_pass=False
is_he_12th_pass=False
is_he_8th_pass=True
JobQualified=is_he_10th_pass or is_he_12th_pass or is_he_8th_pass
print(JobQualified)