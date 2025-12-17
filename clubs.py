from pyscript import document, display

# club information data

clubinfo = {
    "Communication Arts Club": {
        "Description": "A club for students with an eye for creative writing and journalism.",
        "Meeting Time": "Wednesdays and Fridays 3:00 – 4:00 PM",
        "Location": "Room 406",
        "Club Moderator": "Ms. Yannis Fernandez",
        "Number of Members": 23,
        "Category": "Academic - English"
    },
    "Math Club": {
        "Description": "A club for students who enjoy solving problems.",
        "Meeting Time": "Monday 2:30 – 3:00 PM",
        "Location": "Room 404",
        "Club Moderator": "Mr. Nichol Gabuya",
        "Number of Members": 24,
        "Category": "Academic - Math"
    },
    "Social Sciences Club": {
        "Description": "The right club for those who enjoy debates and government.",
        "Meeting Time": "Tuesday 03:00 - 4:00 PM",
        "Location": "Room 409",
        "Club Moderator": "Mr. Roberto Lim",
        "Number of Members": 22,
        "Category": "Academic - Social Studies"
    },
    "Science Club": {
        "Description": "The club of future changemakers in the field of science.",
        "Meeting Time": "Tuesday 03:00 - 04:00 PM",
        "Location": "Room 404",
        "Club Moderator": "Ms. Jameelyn Maramag",
        "Number of Members": 24,
        "Category": "Academic - Science"
    },
    "Dance Club": {
        "Description": "A fun, high-energy club for students who love performing.",
        "Meeting Time": "Tuesday 3:00 – 5:00 PM",
        "Location": "Teatro Preciosa",
        "Club Moderator": "Mr. Alfred Cases",
        "Number of Members": 27,
        "Category": "Non-Academic - Physical Education"
    },
    "Marching Band": {
        "Description": "Empowering students through music.",
        "Meeting Time": "Tuesday and Wednesday 03:00 - 4:30 PM",
        "Location": "Band Room, 6th Floor",
        "Club Moderator": "Mr. Emilio Alumno",
        "Number of Members": 36,
        "Category": "Non-Academic - Music"
    },
    "Glee Club": {
        "Description": "The club for gifted students with angellic voices.",
        "Meeting Time": "Monday 03:00 - 5:00 PM",
        "Location": "High School Music Room",
        "Club Moderator": "Mr. Denver Martin",
        "Number of Members": 30,
        "Category": "Non-Academic - Music"
    },
    "Corps of Cadets Club": {
        "Description": "The club for aspiring cadets of the military.",
        "Meeting Time": "Wednesday 02:30 - 04:30 PM",
        "Location": "Quadrangle/Teatro Preciosa",
        "Club Moderator": "Staff Sgt. Jemima David PA (Res)",
        "Number of Members": 29,
        "Category": "Non-Academic - Leadership Training/Citizenship Advancement Training"
    },
    "Volleyball Club": {
        "Description": "A club for students who love to play volleyball.",
        "Meeting Time": "Wednesday 3:00 – 4:00 PM",
        "Location": "Quadrangle",
        "Club Moderator": "Mr. Adrian Ruiz",
        "Number of Members": 28,
        "Category": "Non-Academic - Physical Education"
    }
}

# club map thing so the values align with club names
clubmap = {
    "cac": "Communication Arts Club",
    "math": "Math Club",
    "socsci": "Social Sciences Club",
    "band": "Marching Band",
    "glee": "Glee Club",
    "cocc": "Corps of Cadets Club",
    "vb": "Volleyball Club"
}

# event handler for club information form
def clubshow(event):
    event.preventDefault()

    document.getElementById("clurbinformation").innerHTML = ""
    selected_value = document.getElementById("club-select").value
    club_name = clubmap[selected_value]
    info = clubinfo[club_name]

    output = f"""
Club Name: {club_name}
Description: {info['Description']}
Meeting Time: {info['Meeting Time']}
Location: {info['Location']}
Club Moderator: {info['Club Moderator']}
Number of Members: {info['Number of Members']}
Category: {info['Category']}
"""

    display(output, target="clurbinformation")
