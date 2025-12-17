from pyscript import document, display # type:ignore

#get values

def general_weighted_average(e):
    first_name = document.getElementById('first_name').value
    last_name = document.getElementById('last_name').value
    
    science = float(document.getElementById('science').value)
    english = float(document.getElementById('english').value)
    ict = float(document.getElementById('ict').value)
    math = float(document.getElementById('math').value)
    filipino = float(document.getElementById('filipino').value)
    physed = float(document.getElementById('physed').value)

    subjects = ['Science', 'Math', 'English', 'Filipino', 'ICT', 'PE']
    summary = f"""
{subjects[0]}: {science:.0f}
||
{subjects[1]}: {math:.0f}
||
{subjects[2]}: {english:.0f}
||
{subjects[3]}: {filipino:.0f}
||
{subjects[4]}: {ict:.0f}
||
{subjects[5]}: {physed:.0f}"""
    
    #gwa calculation

    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + physed * 1)
    total_units = (5 * 3) + 3 + 2 + 1
    gwa = weighted_sum / total_units

    #input validation

    if science < 0 or english < 0 or ict < 0 or math < 0 or filipino < 0 or physed < 0 or \
       science > 100 or english > 100 or ict > 100 or math > 100 or filipino > 100 or physed > 100:
        display("Please enter valid grades between 0 and 100 for all subjects.", target="output")
        return
    
    #display results

    display(f"Name: {first_name} {last_name}", target="output")
    display(summary, target="output")
    display(f"Your general weighted average is {gwa:.2f}", target="output")
