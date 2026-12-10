#Admission System 
print("........ Student Admission Details ........")
d1={
    'Asif Bhat':{

        'Addmisiion no.': 10001,
        'Total Fee': 65000,
        'Fee recieved': 16500,
        'Batch Enrolled': "Data Science"


    },
    'Adnan':{

        'Addmission no.': 10002,
        'Total Fee': 65000,
        'Fee recieved': 20000,
        'Batch Enrolled': "Data Science"
    },
    'Wamiq':{

    'Total Fee': 65000,
    'Fee recieved': 30000,
    'Batch Enrolled': "Data Science"
    }
}
print(d1.get('Wamiq'))